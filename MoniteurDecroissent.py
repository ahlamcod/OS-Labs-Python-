import time
seconds=40

print("Début chrono : 40s")
for i in range(seconds, 0, -1):
 time.sleep(1)
if seconds == 0:
  print("Fin")
