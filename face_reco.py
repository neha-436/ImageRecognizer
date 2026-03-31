import cv2
import face_recognition
import os
import numpy as np

# =========================
# LOAD KNOWN FACES
# =========================
known_face_enc = []
known_face_names = []
known_faces_dir = "images"

for filename in os.listdir(known_faces_dir):
    if filename.lower().endswith((".jpg", ".png", ".jpeg")):
        img_path = os.path.join(known_faces_dir, filename)
        image = face_recognition.load_image_file(img_path)

        encodings = face_recognition.face_encodings(image)

        if len(encodings) > 0:
            known_face_enc.append(encodings[0])
            known_face_names.append(os.path.splitext(filename)[0])
        else:
            print(f"[WARNING] No face found in {filename}")

print(f"[INFO] Loaded {len(known_face_names)} known faces.")

# =========================
# START WEBCAM
# =========================
cap = cv2.VideoCapture(0, cv2.CAP_V4L2)

if not cap.isOpened():
    print("[ERROR] Cannot access webcam")
    exit()

# =========================
# PROCESS VIDEO
# =========================
while True:
    ret, frame = cap.read()
    if not ret:
        print("[ERROR] Failed to grab frame")
        break

    # Resize frame for speed (4x faster)
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    # Detect faces
    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):

        matches = face_recognition.compare_faces(known_face_enc, face_encoding, tolerance=0.5)
        face_distances = face_recognition.face_distance(known_face_enc, face_encoding)

        name = "Unknown"
        confidence = 0

        if len(face_distances) > 0:
            best_match_index = np.argmin(face_distances)

            if matches[best_match_index] and face_distances[best_match_index] < 0.5:
                name = known_face_names[best_match_index]
                confidence = 1 - face_distances[best_match_index]

        # Scale back coordinates (since we resized frame)
        top *= 4
        right *= 4
        bottom *= 4
        left *= 4

        # Choose color
        color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)

        # Draw rectangle
        cv2.rectangle(frame, (left, top), (right, bottom), color, 2)

        # Display name + confidence
        label = f"{name} ({confidence:.2f})" if name != "Unknown" else name
        cv2.putText(frame, label, (left, top - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    # Show output
    cv2.imshow("Face Recognition", frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# =========================
# CLEANUP
# =========================
cap.release()
cv2.destroyAllWindows()