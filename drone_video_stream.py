# from pysimverse import Drone
# import time
# import cv2
# drone = Drone()
# drone.connect()
# time.sleep(2)
# drone.streamon()
# time.sleep(2)
# drone.take_off()
# time.sleep(2)

# while True:
#     frame, success = drone.get_frame()
    
#     cv2.imshow("Drone Feed", frame)
#     cv2.waitKey(1)

# drone.land()
# time.sleep(1)

from pysimverse import Drone
import time
import cv2

drone = Drone()
drone.connect()

time.sleep(2)

drone.streamon()
time.sleep(3)

drone.take_off()
time.sleep(2)

try:
    while True:
        frame, is_success = drone.get_frame()

        print("Success:", is_success)

        if not is_success or frame is None:
            time.sleep(0.1)
            continue

        cv2.imshow("Drone Feed", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break

        time.sleep(0.01)

except Exception as e:
    print("ERROR:", e)

finally:
    print("Landing...")
    drone.land()
    cv2.destroyAllWindows()