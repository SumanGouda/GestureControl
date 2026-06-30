from src.controls.system_control import SystemControl
import time

sc = SystemControl()
sc.set_volume(50)
print("Volume set to 50, check your system volume slider")
time.sleep(2)
sc.set_brightness(70)
print("Brightness set to 70, check your screen")