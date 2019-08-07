# import numpy as np
import cv2
import numpy as np
import time
import math
import matplotlib.pyplot as plt

# Checks if a matrix is a valid rotation matrix.
def isRotationMatrix(R) :
    Rt = np.transpose(R)
    shouldBeIdentity = np.dot(Rt, R)
    I = np.identity(3, dtype = R.dtype)
    n = np.linalg.norm(I - shouldBeIdentity)
    return n < 1e-6
 
 
# Calculates rotation matrix to euler angles
# The result is the same as MATLAB except the order
# of the euler angles ( x and z are swapped ).
def rotationMatrixToEulerAngles(R) :
 
    assert(isRotationMatrix(R))
     
    sy = math.sqrt(R[0,0] * R[0,0] +  R[1,0] * R[1,0])
     
    singular = sy < 1e-6
 
    if  not singular :
        x = math.atan2(R[2,1] , R[2,2])
        y = math.atan2(-R[2,0], sy)
        z = math.atan2(R[1,0], R[0,0])
    else :
        x = math.atan2(-R[1,2], R[1,1])
        y = math.atan2(-R[2,0], sy)
        z = 0
 
    return np.array([x, y, z])

#cap = cv2.VideoCapture('media/cplvid4.mp4')
cap = cv2.VideoCapture(1)
cap2 = cv2.VideoCapture(2)
cap3 = cv2.VideoCapture(3)

codec = cv2.VideoWriter_fourcc(*'mp4v')
out = None

aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_ARUCO_ORIGINAL)

calib_file = cv2.FileStorage("calib_images/azam/test.yaml", cv2.FILE_STORAGE_READ)

# Note : we also have to specify the type to retrieve otherwise we only get a
# FileNode object back instead of a matrix
camera_matrix = calib_file.getNode("camera_matrix").mat()
dist_coeff = calib_file.getNode("dist_coeff").mat()

#print(camera_matrix)
#print(dist_coeff)

calib_file.release()

skip = -1

t_end = time.time() + 15

rvecs_list = list()

forward,backward = False,False

while(cap.isOpened() and cap2.isOpened() and cap3.isOpened()):
    ret, frame = cap.read()
    ret2, frame2 = cap2.read()
    ret3, frame3 = cap3.read()

    if not ret or not ret2 or not ret3:
        break
    
    forward, backward = False, False

    skip = skip+1
    if (skip == 10):
        skip = 0
    
    if (skip != 0):
        continue

    #frame = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)

    corners, ids, _ = cv2.aruco.detectMarkers(frame, aruco_dict)
    corners2, ids2, _ = cv2.aruco.detectMarkers(frame2, aruco_dict)
    corners3, ids3, _ = cv2.aruco.detectMarkers(frame3, aruco_dict)
    img = cv2.aruco.drawDetectedMarkers(frame, corners, ids,(0,255,0))
    img2 = cv2.aruco.drawDetectedMarkers(frame2, corners2, ids2,(0,255,0))
    img3 = cv2.aruco.drawDetectedMarkers(frame3, corners3, ids3,(0,255,0))
    
    if np.all(ids != None):
        rvecs, tvecs, _objPoints = cv2.aruco.estimatePoseSingleMarkers(corners, 0.110, camera_matrix, dist_coeff)
        for i in range(rvecs.shape[0]):
            img = cv2.aruco.drawAxis(frame, camera_matrix, dist_coeff, rvecs[i], tvecs[i], 0.1)
            #mat, _ = cv2.Rodrigues(rvecs[i][0])
            #rvecs_list.append(rotationMatrixToEulerAngles(mat))
    
    if np.all(ids2 != None):
        rvecs, tvecs, _objPoints = cv2.aruco.estimatePoseSingleMarkers(corners2, 0.110, camera_matrix, dist_coeff)
        for i in range(rvecs.shape[0]):
            img2 = cv2.aruco.drawAxis(frame2, camera_matrix, dist_coeff, rvecs[i], tvecs[i], 0.1)
            #mat, _ = cv2.Rodrigues(rvecs[i][0])
            #rvecs_list.append(rotationMatrixToEulerAngles(mat))
    
    if np.all(ids3 != None):
        rvecs, tvecs, _objPoints = cv2.aruco.estimatePoseSingleMarkers(corners3, 0.110, camera_matrix, dist_coeff)
        for i in range(rvecs.shape[0]):
            img3 = cv2.aruco.drawAxis(frame3, camera_matrix, dist_coeff, rvecs[i], tvecs[i], 0.1)
            #mat, _ = cv2.Rodrigues(rvecs[i][0])
            #rvecs_list.append(rotationMatrixToEulerAngles(mat))

    if out is None:
        out = cv2.VideoWriter('media/cplvid4_processed.mp4', codec, 24.98, (img.shape[1], img.shape[0]))

    if np.all(ids != None):
        for i in range(ids.shape[0]):
            if ids[i] == 18:
                forward = True
            elif ids[i] == 6:
                backward = True
    
    if np.all(ids2 != None):
        for i in range(ids2.shape[0]):
            if ids2[i] == 18:
                forward = True
            elif ids2[i] == 6:
                backward = True
    
    if np.all(ids3 != None):
        for i in range(ids3.shape[0]):
            if ids3[i] == 18:
                forward = True
            elif ids3[i] == 6:
                backward = True
    
    if (forward and backward):
        print("Turn right")
    elif (forward):
        print("Forward")
    elif (backward):
        print("Backward")
    else:
        print("No marker")
    
    #out.write(img)

    cv2.imshow('frame', img)
    cv2.imshow('frame2', img2)
    cv2.imshow('frame3', img3)
    
    if cv2.waitKey(15) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()

'''
rvecs_list = np.array(rvecs_list)

fig = plt.figure()
plt.subplot(3,1,1)
plt.plot(rvecs_list[:,0])

plt.subplot(3,1,2)
plt.plot(rvecs_list[:,1])

plt.subplot(3,1,3)
plt.plot(rvecs_list[:,2])

plt.show()
'''