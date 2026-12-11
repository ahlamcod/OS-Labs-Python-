import os
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS
import webbrowser
import urllib.parse

# --- CONFIGURATION ---
# IMPORTANT: Replace with your actual Google Maps Static API key
API_KEY = "YOUR_API_KEY_HERE" 
# Replace with the path to the folder containing your photos
IMAGE_FOLDER = "path/to/your/images" 
# --- END CONFIGURATION ---

def get_gps_data(image_path):
    """
    Extracts GPS coordinates (latitude, longitude) from an image file's EXIF data.
    Returns a tuple (latitude, longitude) or None if no GPS data is found.
    """
    try:
        image = Image.open(image_path)
        exif_data = image._getexif()

        if not exif_data:
            return None

        # Find the GPSInfo tag
        gps_info = None
        for tag_id, value in exif_data.items():
            tag = TAGS.get(tag_id, tag_id)
            if tag == "GPSInfo":
                gps_info = value
                break
        
        if not gps_info:
            return None

        # Create a dictionary for easier GPS tag lookup
        gps_data = {}
        for gps_tag in gps_info.keys():
            tag_name = GPSTAGS.get(gps_tag, gps_tag)
            gps_data[tag_name] = gps_info[gps_tag]

        # Extract and convert latitude and longitude
        def convert_to_degrees(value):
            """Helper function to convert GPS coordinates to decimal degrees."""
            d = float(value[0])
            m = float(value[1])
            s = float(value[2])
            return d + (m / 60.0) + (s / 3600.0)

        lat = convert_to_degrees(gps_data.get('GPSLatitude'))
        lon = convert_to_degrees(gps_data.get('GPSLongitude'))

        # Adjust sign based on reference (N/S, E/W)
        if gps_data.get('GPSLatitudeRef') == 'S':
            lat = -lat
        if gps_data.get('GPSLongitudeRef') == 'W':
            lon = -lon
            
        return (lat, lon)

    except Exception as e:
        print(f"Error processing {image_path}: {e}")
        return None

def get_image_date(image_path):
    """Extracts the original date and time from an image's EXIF data."""
    try:
        image = Image.open(image_path)
        exif_data = image._getexif()
        if not exif_data:
            return None
        
        for tag_id, value in exif_data.items():
            tag = TAGS.get(tag_id, tag_id)
            if tag == "DateTimeOriginal":
                return value
    except Exception:
        return None
    return None

def generate_map_url(coordinates, api_key):
    """
    Generates a Google Static Maps URL with a polyline drawn through the coordinates.
    """
    if not coordinates or len(coordinates) < 2:
        print("Not enough GPS coordinates to draw a path.")
        return None

    # The 'path' parameter for the Static Maps API
    path_points = "|".join([f"{lat},{lon}" for lat, lon in coordinates])
    
    # Base URL for the Static Maps API
    base_url = "https://maps.googleapis.com/maps/api/staticmap?"
    
    # Parameters for the map
    params = {
        "size": "800x600", # Map dimensions
        "path": f"color:0x0000ff|weight:5|{path_points}", # Blue line, 5px weight
        "key": api_key,
    }
    
    # Automatically center and zoom the map to fit the path
    # This requires the 'visible' parameter instead of 'center' and 'zoom'
    params["visible"] = path_points

    # Construct the full URL
    url = base_url + urllib.parse.urlencode(params)
    return url

if __name__ == "__main__":
    if API_KEY == "YOUR_API_KEY_HERE" or IMAGE_FOLDER == "path/to/your/images":
        print("!!! Please update the API_KEY and IMAGE_FOLDER variables in the script. !!!")
    else:
        photo_data = []
        print(f"Scanning images in: {IMAGE_FOLDER}")

        # 1. Loop through all images in the folder
        for filename in os.listdir(IMAGE_FOLDER):
            if filename.lower().endswith(('.jpg', '.jpeg', '.png', '.tiff')):
                image_path = os.path.join(IMAGE_FOLDER, filename)
                gps = get_gps_data(image_path)
                date = get_image_date(image_path)
                
                if gps:
                    photo_data.append({'date': date, 'coords': gps, 'filename': filename})

        if not photo_data:
            print("No GPS data found in any images.")
        else:
            # 2. Sort the data by date to create a proper itinerary
            # We filter out photos without a date before sorting
            dated_photos = [p for p in photo_data if p['date'] is not None]
            undated_photos = [p for p in photo_data if p['date'] is not None]

            dated_photos.sort(key=lambda x: x['date'])
            
            # Combine sorted dated photos with undated ones (at the end)
            sorted_photo_data = dated_photos + undated_photos

            # Extract the ordered coordinates
            ordered_coords = [p['coords'] for p in sorted_photo_data]
            
            print(f"\nFound GPS data for {len(sorted_photo_data)} photos.")
            print("Sorted by date (where available):")
            for p in sorted_photo_data:
                print(f"  - {p['filename']} at {p['coords']} (Date: {p['date']})")

            # 3. Generate the map URL
            map_url = generate_map_url(ordered_coords, API_KEY)

            if map_url:
                print("\n" + "="*50)
                print("Your Google Maps Itinerary URL:")
                print(map_url)
                print("="*50)
                
                # 4. (Optional) Automatically open the URL in your web browser
                try:
                    webbrowser.open(map_url)
                    print("\nMap opened in your default browser.")
                except Exception as e:
                    print(f"\nCould not open browser automatically: {e}")
                    print("Please copy and paste the URL above into your browser.")
