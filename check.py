# import cv2

# cap = cv2.VideoCapture("/dev/video0")

# if not cap.isOpened():
#     print("❌ Camera not found")
#     exit()

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         print("❌ Failed to grab frame")
#         break

#     cv2.imshow("Webcam Test", frame)
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()

# import face_recognition

# face_locations = face_recognition.face_locations(frame)
# print(f"Faces found: {len(face_locations)}")

# import cv2

# for i in range(2):  # test both video devices
#     cap = cv2.VideoCapture(i, cv2.CAP_V4L2)  # use Linux camera API
#     if not cap.isOpened():
#         print(f"Camera {i} ❌ not opening")
#         continue
#     ret, frame = cap.read()
#     if ret:
#         print(f"✅ Camera {i} works")
#         cv2.imshow(f"Camera {i}", frame)
#         cv2.waitKey(2000)  # show for 2 seconds
#     cap.release()

# cv2.destroyAllWindows()


# import cv2

# cap = cv2.VideoCapture(1, cv2.CAP_V4L2)  # explicitly use Video4Linux2 API

# if not cap.isOpened():
#     print("❌ Could not open camera")
#     exit()

# cap.set(3, 1280)  # width
# cap.set(4, 720)  # height

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         print("❌ Failed to grab frame")
#         break

#     cv2.imshow('Webcam', frame)
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()

# import cv2
# print(cv2.getBuildInformation())

import cv2

cap = cv2.VideoCapture(0, cv2.CAP_V4L2)  # try video0
if not cap.isOpened():
    cap = cv2.VideoCapture(1, cv2.CAP_V4L2)  # try video1

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Failed to grab frame")
        break
    cv2.imshow("Test Webcam", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()



