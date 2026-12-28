import cv2
import numpy as np
import time

cap =cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error:Cannot access camera")
    exit()

lower_blue = np.array([100, 80, 50])
upper_blue = np.array([140, 255, 255])

time.sleep(2) 

ret, background = cap.read()
if not ret:
    cap.release()
    exit()

background = cv2.flip(background, 1)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame, 1)

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    background_part = cv2.bitwise_and(background, background, mask=mask)
    inverted_mask = cv2.bitwise_not(mask)

    foreground_part = cv2.bitwise_and(frame, frame, mask=inverted_mask)

    final_output = cv2.add(background_part, foreground_part)

    cv2.imshow("Invisible Cloak", final_output)



    # cv2.imshow('Blue mask', cv2.resize(mask, (480, 270)))
    # cv2.imshow('Webcam', cv2.resize(frame,(480, 270)))

    # cv2.imshow("Background Part", cv2.resize(background_part, (640, 360)))

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break   

    # cv2.imshow('Webcam2', mask)
    # if cv2.waitKey(1) & 0xFF == ord('q'):
    #     break   

    # cv2.imshow('Webcam2', hsv)
    # if cv2.waitKey(1) & 0xFF == ord('q'):
    #     break   

cap.release()
cv2.destroyAllWindows()