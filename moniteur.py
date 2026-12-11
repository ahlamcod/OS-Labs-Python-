import time # time module allows working with time-related functions
allocatedTime = 60 # Set 60 sec for the game to last 
startTime = time.time() # Record the start time of the game
#time.time() returns the current time since Unix epoch or creation in seconds
gameOver = False
while gameOver==False:
 # Add Code for the game...
 time.sleep(1) # Wait for 1 second to avoid looping too fast
 elapsedTime = time.time() - startTime # Calculate how much time has passed since the game started
 if elapsedTime >= allocatedTime:
  gameOver = True
print("Game over!") # Once the loop is done (time's up), display "Game over!"
