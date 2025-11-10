import numpy as np
import cv2 
import imutils
import datetime

# Load the gun cascade classifier
gun_cascade = cv2.CascadeClassifier('cascade.xml')

# Initialize camera
camera = cv2.VideoCapture(0)

# Check if camera opened successfully
if not camera.isOpened():
    print("Error: Could not open camera.")
    exit()

firstFrame = None
gun_exist = False

while True:
    ret, frame = camera.read()
    if not ret:
        print("Error: Could not read frame.")#pip install --user imutils

        break

    frame = imutils.resize(frame, width=500)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) #pip install opencv-contrib-python


    # Detect guns
    guns = gun_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5, minSize=(100, 100))

    if len(guns) > 0:
        gun_exist = True

    for (x, y, w, h) in guns:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)  # Red box for better visibility

    if firstFrame is None:
        firstFrame = gray
        continue

    cv2.imshow("Gun Detection Feed", frame)

    # Exit condition
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break

# Final gun detection message
if gun_exist:
    print("Gun Detected!")
else:
    print("Gun Not Detected.")

# Cleanup
camera.release()
cv2.destroyAllWindows()
