from pysimverse import Drone
import time
drone = Drone()
drone.connect()
drone.take_off()
left_right = 0
forward_backward=50
up_down=0
yaw=0
drone.rotate(180)
while True:
    drone.send_rc_control(left_right,forward_backward,up_down,yaw)
    # left_right=left_right+5
    # forward_backward=forward_backward+2
    

drone.land()
time.sleep(1)