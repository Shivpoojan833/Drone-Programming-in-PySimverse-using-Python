# from pysimverse import Drone
# import time
# import keyboard

# drone = Drone()
# drone.connect()

# time.sleep(2)

# drone.streamon()
# time.sleep(2)

# drone.take_off()
# time.sleep(2)

# speed = 50

# print("Controls: WASD (move), arrows (up/down/yaw), Q (quit)")

# try:
#     while True:
#         left_right = 0
#         forward_backward = 0
#         up_down = 0
#         yaw = 0

#         # Movement
#         if keyboard.is_pressed('w'):
#             forward_backward = speed
#         elif keyboard.is_pressed('s'):
#             forward_backward = -speed

#         if keyboard.is_pressed('a'):
#             left_right = -speed
#         elif keyboard.is_pressed('d'):
#             left_right = speed

#         # Vertical
#         if keyboard.is_pressed('up'):
#             up_down = speed
#         elif keyboard.is_pressed('down'):
#             up_down = -speed

#         # Rotation
#         if keyboard.is_pressed('left'):
#             yaw = -speed
#         elif keyboard.is_pressed('right'):
#             yaw = speed

#         # Exit
#         if keyboard.is_pressed('q'):
#             print("Landing...")
#             break

#         drone.send_rc_control(left_right, forward_backward, up_down, yaw)

#         time.sleep(0.05)

# finally:
#     drone.land()

from pysimverse import Drone
import time
import keyboard

# Initialize drone
drone = Drone()
drone.connect()

time.sleep(2)

drone.streamon()
time.sleep(2)

drone.take_off()
time.sleep(2)

# Speed tuning (balanced control)
lr_speed = 20   # left/right (reduced sensitivity)
fb_speed = 50   # forward/backward
ud_speed = 40   # up/down
yaw_speed = 20  # rotation (reduced sensitivity)

print("Controls:")
print("W/S -> Forward/Backward")
print("A/D -> Left/Right")
print("Arrow Up/Down -> Up/Down")
print("Arrow Left/Right -> Rotate")
print("Q -> Land & Exit")

try:
    while True:
        left_right = 0
        forward_backward = 0
        up_down = 0
        yaw = 0

        # Forward / Backward
        if keyboard.is_pressed('w'):
            forward_backward = fb_speed
        elif keyboard.is_pressed('s'):
            forward_backward = -fb_speed

        # Left / Right (less sensitive)
        if keyboard.is_pressed('a'):
            left_right = -lr_speed
        elif keyboard.is_pressed('d'):
            left_right = lr_speed

        # Up / Down
        if keyboard.is_pressed('up'):
            up_down = ud_speed
        elif keyboard.is_pressed('down'):
            up_down = -ud_speed

        # Rotation (less sensitive)
        if keyboard.is_pressed('left'):
            yaw = -yaw_speed
        elif keyboard.is_pressed('right'):
            yaw = yaw_speed

        # Exit condition
        if keyboard.is_pressed('q'):
            print("Landing...")
            break

        # Send control command
        drone.send_rc_control(left_right, forward_backward, up_down, yaw)

        # Small delay for stability
        time.sleep(0.05)

finally:
    drone.land()