import cv2
import mediapipe
import pyautogui 

camera = cv2.VideoCapture(0)
while True:
    img = camera.read()
    cv2.imshow("Hand Movement Video Capture",img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break



