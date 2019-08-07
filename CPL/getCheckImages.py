# import numpy as np
import cv2
import datetime

#cap = cv2.VideoCapture('media/video4.mp4')
cap = cv2.VideoCapture(0)

i = 0

while(cap.isOpened()):
    ret, frame = cap.read()

    if not ret:
        break

    i = i+1
    if (i == 5):
        i = 0

    if (i != 0):
        continue

    ret, corners = cv2.findChessboardCorners(cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY), (8,6), None)

    if ret:
        #img = cv2.drawChessboardCorners(frame, (8,6), corners, ret)
        img = frame
        filename = datetime.datetime.now().strftime('%Y%m%d_%Hh%Mm%Ss%f') + '.jpg'
        cv2.imwrite("calib_images/native/" + filename, frame)
        cv2.imshow('img',img)
        cv2.waitKey(500)

cap.release()
cv2.destroyAllWindows()