from pysimverse import Drone
import time
drone = Drone()
drone.connect()
drone.take_off()


#UP DOWN CODE
# drone.move_down(40)
# time.sleep(2)
# drone.move_up(40)
# time.sleep(2)
# time.sleep(3)


#LEFT RIGHT CODE
# drone.move_left(20)
# time.sleep(2)
# drone.move_right(30)
# time.sleep(2)

#FORWARD BACKWARD CODE
# drone.set_speed(50)
# drone.move_backward(150)
# drone.rotate(-10)
# time.sleep(2)
# drone.move_backward(10)
# time.sleep(2)


drone.land()
time.sleep(1)