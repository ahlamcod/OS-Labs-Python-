# --- Importation des bibliothèques nécessaires ---
import os                             # pour manipuler les chemins de fichiers
from PIL import Image, ExifTags       # pour lire les métadonnées EXIF des photos
from pillow_heif import register_heif_opener  # pour supporter les images HEIC/HEIF (iPhone)
import folium                         # pour créer des cartes interactives HTML

# --- Activer le support des images HEIC/HEIF ---
register_heif_opener()

# --- Nom du dossier contenant les photos à analyser ---
IMAGE_FOLDER = "pics"

# =====================================================================
# Préparation des tags EXIF
# =====================================================================

# ExifTags.TAGS : contient une correspondance entre les IDs EXIF et leurs noms
# Exemple : { 34853: 'GPSInfo', 306: 'DateTime', ... }
# Ici, on inverse ce dictionnaire pour obtenir { 'GPSInfo': 34853, ... }
TAGS = {v: k for k, v in ExifTags.TAGS.items()}

# Sous-tags spécifiques à la partie GPS
GPSTAGS = ExifTags.GPSTAGS

# Identifiant EXIF de la balise GPS principale
GPSINFO_ID = TAGS.get("GPSInfo")


# =====================================================================
#Fonctions utilitaires
# =====================================================================

def _as_float(x):
    """
    Convertit une valeur rationnelle EXIF en float.
    Certaines valeurs EXIF sont stockées sous forme de fractions (ex: (num, den)).
    Cette fonction convertit tout cela en un nombre réel standard.
    """
    try:
        # Cas 1 : tuple (num, den)
        if isinstance(x, tuple) and len(x) == 2:
            num, den = x
            return float(num) / (float(den) if float(den) != 0 else 1.0)
        # Cas 2 : objet rationnel de PIL ou déjà float
        return float(x)
    except Exception:
        # En cas d'erreur, on essaie quand même de forcer en float
        return float(x)


def dms_to_dd(dms):
    """
    Convertit des coordonnées en degrés/minutes/secondes (DMS)
    vers des degrés décimaux (DD).
    
    Exemple : (48, 51, 29) → 48.85806
    """
    d, m, s = dms
    return _as_float(d) + _as_float(m)/60.0 + _as_float(s)/3600.0


# =====================================================================
# Extraction des coordonnées GPS d'une image
# =====================================================================

def get_gps(image_path):
    """
    Lit une image et retourne ses coordonnées GPS (latitude, longitude)
    sous forme de tuple (lat, lon) en degrés décimaux.
    Retourne None si l'image ne contient pas de données GPS.
    """
    try:
        # Ouvrir l'image avec Pillow
        img = Image.open(image_path)

        # Récupérer toutes les métadonnées EXIF
        exif = img._getexif()

        # Vérifier si des données GPS existent
        if not exif or GPSINFO_ID not in exif:
            return None

        # Extraire le sous-dictionnaire GPS
        gps_info = exif[GPSINFO_ID]

        # Traduire les identifiants numériques en noms lisibles
        gps = {GPSTAGS.get(k, k): v for k, v in gps_info.items()}

        # Vérifier que les champs essentiels existent
        if 'GPSLatitude' not in gps or 'GPSLongitude' not in gps:
            return None

        # Conversion des coordonnées en degrés décimaux
        lat = dms_to_dd(gps['GPSLatitude'])
        lon = dms_to_dd(gps['GPSLongitude'])

        # Lecture des références N/S et E/W
        lat_ref = gps.get('GPSLatitudeRef', 'N')
        lon_ref = gps.get('GPSLongitudeRef', 'E')

        # Si les références sont en bytes, on les convertit en texte
        if isinstance(lat_ref, bytes):
            lat_ref = lat_ref.decode(errors='ignore')
        if isinstance(lon_ref, bytes):
            lon_ref = lon_ref.decode(errors='ignore')

        # Si au sud ou à l'ouest, on inverse le signe
        if lat_ref.upper().startswith('S'):
            lat = -lat
        if lon_ref.upper().startswith('W'):
            lon = -lon

        # Retourner les coordonnées GPS
        return (lat, lon)

    except Exception as e:
        # En cas d'erreur, on affiche le nom du fichier et l'erreur
        print(f"Erreur lecture GPS {os.path.basename(image_path)}: {e}")
        return None


# =====================================================================
# Parcours du dossier d'images
# =====================================================================

points = []  # liste où on stockera les tuples (nom_fichier, (lat, lon))

for name in sorted(os.listdir(IMAGE_FOLDER)):
    # Vérifier l'extension de chaque fichier
    if name.lower().endswith(('.jpg', '.jpeg', '.tif', '.tiff', '.heic', '.heif')):
        path = os.path.join(IMAGE_FOLDER, name)
        gps = get_gps(path)
        if gps:
            points.append((name, gps))


# =====================================================================
# Génération de la carte Folium
# =====================================================================

if not points:
    print("Aucun GPS trouvé. Vérifie que les fichiers sont bien les originaux (et non compressés).")
else:
    print(f"Points trouvés: {len(points)}")

    # Centrer la carte sur le premier point
    (first_lat, first_lon) = points[0][1]
    m = folium.Map(location=[first_lat, first_lon], zoom_start=14)

    # Liste des coordonnées pour relier les points
    latlons = []

    for name, (lat, lon) in points:
        # Ajouter un marqueur pour chaque photo
        folium.Marker([lat, lon], popup=name).add_to(m)
        latlons.append([lat, lon])

    # Si plusieurs points, tracer une ligne entre eux
    if len(latlons) >= 2:
        folium.PolyLine(latlons).add_to(m)

    # Sauvegarder la carte dans un fichier HTML
    m.save("itineraire.html")
    print("Carte générée : itineraire.html")

