import numpy as np
import cv2

def quaternion_multiply(quaternion1, quaternion0):
    w0, x0, y0, z0 = quaternion0
    w1, x1, y1, z1 = quaternion1
    return np.array([-x1 * x0 - y1 * y0 - z1 * z0 + w1 * w0,
                     x1 * w0 + y1 * z0 - z1 * y0 + w1 * x0,
                     -x1 * z0 + y1 * w0 + z1 * x0 + w1 * y0,
                     x1 * y0 - y1 * x0 + z1 * w0 + w1 * z0], dtype=np.float64)

#cap = cv2.VideoCapture('media/video4.mp4')
cap = cv2.VideoCapture(0)

codec = cv2.VideoWriter_fourcc(*'mp4v')
out = None

aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_ARUCO_ORIGINAL)
calib_file = cv2.FileStorage("calib_images/native/test.yaml", cv2.FILE_STORAGE_READ)

camera_matrix = calib_file.getNode("camera_matrix").mat()
dist_coeff = calib_file.getNode("dist_coeff").mat()

while(cap.isOpened()):
    ret, frame = cap.read()

    if not ret:
        break

    #frame = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)

    corners, ids, _ = cv2.aruco.detectMarkers(frame, aruco_dict)
    img = cv2.aruco.drawDetectedMarkers(frame, corners, ids,(0,255,0))

    if np.all(ids != None):
        rvecs, tvecs, _objPoints = cv2.aruco.estimatePoseSingleMarkers(corners, 0.110, camera_matrix, dist_coeff)
        for i in range(rvecs.shape[0]):
            img = cv2.aruco.drawAxis(frame, camera_matrix, dist_coeff, rvecs[i], tvecs[i], 0.1)
            mag = np.linalg.norm(rvecs[i])
            normalized = rvecs[i]/mag
            quat = np.append(np.cos(mag/2), normalized*np.sin(mag/2))
            
            # reset quat ref frame
            quat = quaternion_multiply(np.array([0,-1,0,0]), quat)

            twist = np.array([quat[0], 0,0,quat[3]])
            twist = twist/np.linalg.norm(twist)
            mag = np.linalg.norm(twist)

            angle = np.arctan2(twist[3],twist[0])*2
            #print("Twist:",twist)
            if (angle > np.pi):
                angle = -(2*np.pi - angle)
            elif (angle < -np.pi):
                angle = angle + 2*np.pi
            print("Angle:",angle*180/np.pi)
            

    #if out is None:
    #    out = cv2.VideoWriter('video4_processed.mp4', codec, 25.0, (img.shape[1], img.shape[0]))

    #out.write(img)


    cv2.imshow('frame', img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()