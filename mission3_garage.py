from pysimverse import Drone
import time
drone = Drone()
drone.connect()
drone.take_off(50)
drone.set_speed(200)
drone.move_left(250)
drone.move_forward(350)
drone.move_right(500)
drone.move_backward(200)



drone.land()
time.sleep(1)