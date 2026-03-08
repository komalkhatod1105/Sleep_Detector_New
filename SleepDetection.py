import cv2
import time
from pygame import mixer

# alarm setup
mixer.init()
mixer.music.load("alarm.mp3")

# correct cascade paths
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye_tree_eyeglasses.xml")

# start camera
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# check camera
if not cap.isOpened():
    print("Camera not detected")
    exit()

a = 0
b = 0
c = time.time()

while True:

    ret, img = cap.read()

    if not ret:
        print("Frame capture failed")
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray,1.3,5)

    if len(faces) == 0:
        print("No face detected")

    for (x,y,w,h) in faces:

        cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)

        roi_gray = gray[y:y+h,x:x+w]
        roi_color = img[y:y+h,x:x+w]

        eyes = eye_cascade.detectMultiScale(roi_gray)

        # check every 15 seconds
        if (time.time()-c) >= 15:

            if (a+b) > 0:

                ratio = a/(a+b)

                if ratio >= 0.2:
                    mixer.music.play()
                    print("ALERT !!!",a,b,ratio)
                else:
                    print("SAFE",ratio)

            c = time.time()
            a = 0
            b = 0

        if len(eyes) == 0:
            a += 1
            print("Eyes Closed")
        else:
            b += 1
            print("Eyes Open")

        for (ex,ey,ew,eh) in eyes:
            cv2.rectangle(roi_color,(ex,ey),(ex+ew,ey+eh),(0,255,0),2)

    cv2.imshow("Sleep Detector",img)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()