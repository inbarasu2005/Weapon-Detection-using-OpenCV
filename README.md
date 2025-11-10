# Weapon-Detection-using-OpenCV
This project detects guns or weapons in real-time using a webcam feed and OpenCV’s Haar Cascade Classifier. It continuously monitors live video frames, detects objects resembling guns, and alerts the user if a weapon is found.  The system is ideal for security monitoring, surveillance systems, or AI-based safety projects.
-----------------------------

This project detects weapons (guns) in real-time using a webcam feed and a Haar Cascade Classifier.

Files Included:
- weapones.py : The main detection script.
- requirements.txt : Python dependencies for the project.

You need to add the 'cascade.xml' file (trained Haar cascade for gun detection) in this same folder.
Download it from an open-source source such as:
https://github.com/Gun-Detection-OpenCV/blob/master/cascade.xml

How to Run:
1. Install dependencies:
   pip install -r requirements.txt

2. Run the script:
   python weapones.py

3. Press 'q' to quit the live camera feed.

Make sure your webcam is connected and cascade.xml is in the same folder.
