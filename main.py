import cv2

# Load Haarcascade files
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 
                                     'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 
                                    'haarcascade_eye.xml')
smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 
                                      'haarcascade_smile.xml')

cap = cv2.VideoCapture(0)

blink_counter = 0
eye_closed_frames = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    # Count number of faces
    face_count = len(faces)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]

        # Detect Eyes
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.3, 5)

        if len(eyes) == 0:
            eye_closed_frames += 1
        else:
            if eye_closed_frames > 5:  # threshold for blink
                blink_counter += 1
            eye_closed_frames = 0

        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(roi_color, (ex, ey), 
                          (ex+ew, ey+eh), (0, 255, 0), 2)

        # Detect Smile
        smiles = smile_cascade.detectMultiScale(
            roi_gray,
            scaleFactor=1.8,
            minNeighbors=20
        )

        for (sx, sy, sw, sh) in smiles:
            cv2.rectangle(roi_color, (sx, sy), 
                          (sx+sw, sy+sh), (0, 0, 255), 2)
            cv2.putText(frame, "Smiling 😊", 
                        (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7, (0, 0, 255), 2)

    # Display counters
    cv2.putText(frame, f'Faces: {face_count}', 
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (255, 255, 0), 2)

    cv2.putText(frame, f'Blinks: {blink_counter}', 
                (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (0, 255, 255), 2)

    cv2.imshow("Face | Smile | Blink Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()