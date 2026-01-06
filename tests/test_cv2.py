import cv2
import os

try:
    print(f"OpenCV Version: {cv2.__version__}")
    cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    print(f"Cascade Path: {cascade_path}")
    if os.path.exists(cascade_path):
        print("Cascade file found.")
    else:
        print("Cascade file NOT found.")
        
    face_cascade = cv2.CascadeClassifier(cascade_path)
    if not face_cascade.empty():
        print("Cascade loaded successfully.")
    else:
        print("Cascade load failed.")

except Exception as e:
    print(f"Error: {e}")
