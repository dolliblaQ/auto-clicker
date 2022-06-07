import keyboard
import time

# Sends 20 "key down" events in 0.1 second intervals, followed by a single
# "key up" event.
for i in range(20):
    keyboard.press('a')
    time.sleep(0.1)
keyboard.release('a')

# updated 2024-09-20T12:25:46

# updated 2024-04-30T22:40:50

# updated 2022-06-07T07:07:30
