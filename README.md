# Face, Smile & Blink Detection using OpenCV

## 📌 Project Overview

This project is a real-time computer vision application developed using **Python** and **OpenCV**. It detects human faces through a webcam, identifies eyes and smiles, and counts the number of blinks performed by the user.

The application demonstrates the use of **Haar Cascade Classifiers** for object detection and provides live visual feedback by drawing bounding boxes around detected facial features.

---

## 🎯 Features

- 👤 Real-time face detection
- 👀 Eye detection
- 😊 Smile detection
- 👁️ Blink counting
- 📹 Live webcam feed processing
- 📊 Displays:
  - Number of faces detected
  - Total blink count
  - Smile status ("Smiling")

---

## 🛠️ Technologies Used

- Python 3.x
- OpenCV (cv2)
- Haar Cascade Classifiers

---

## 📂 Project Structure

```
FaceSmileBlinkDetection/
│
├── main.py
├── README.md
```

*(Haar Cascade XML files are loaded directly from OpenCV's built-in data folder.)*

---

## ⚙️ How It Works

### Face Detection
- Captures live video using the webcam.
- Converts each frame into grayscale.
- Detects faces using:
  - `haarcascade_frontalface_default.xml`

### Eye Detection
- Searches for eyes within the detected face region.
- Draws green rectangles around detected eyes.

### Blink Detection
- If no eyes are detected for several consecutive frames, the application assumes the user blinked.
- Blink count increases after the eyes reopen.

### Smile Detection
- Detects smiles using:
  - `haarcascade_smile.xml`
- Displays:
```
Smiling 😊
```
above the detected face.

---

## ▶️ Installation

### 1. Clone the repository

```bash
git clone <repository-link>
```

### 2. Navigate to the project

```bash
cd FaceSmileBlinkDetection
```

### 3. Install dependencies

```bash
pip install opencv-python
```

---

## ▶️ Run the Project

```bash
python main.py
```

Press **Q** to exit the application.

---

## 📸 Output

The application displays:

- Blue rectangle → Face
- Green rectangles → Eyes
- Red rectangle → Smile
- Face Counter
- Blink Counter
- "Smiling 😊" text when a smile is detected

---

## 🧠 AI/ML Concepts Used

Although Haar Cascade is a classical computer vision technique rather than a deep learning model, this project demonstrates several important AI and Machine Learning concepts:

- Object Detection
- Feature Extraction
- Face Detection
- Eye Detection
- Smile Recognition
- Real-time Video Processing
- Human Facial Feature Analysis

---

## 📌 Libraries Used

```python
import cv2
```

OpenCV provides:

- Video Capture
- Image Processing
- Haar Cascade Detection
- Drawing Bounding Boxes
- Display Window

---

## 📈 Applications

- Driver drowsiness monitoring (basic blink tracking)
- Smart attendance systems
- Human-computer interaction
- Facial expression analysis
- Classroom monitoring
- Basic surveillance systems

---

## 🚀 Future Enhancements

Possible improvements include:

- Deep learning-based face detection (DNN)
- Emotion recognition
- Head pose estimation
- Eye Aspect Ratio (EAR) based blink detection using MediaPipe or Dlib
- Face recognition
- Multiple person tracking
- Blink rate analysis
- Fatigue detection
- Attendance integration
- Performance optimization for higher FPS

---

## ✅ Current Functionality

✔ Face Detection

✔ Eye Detection

✔ Smile Detection

✔ Blink Counting

✔ Multiple Face Detection

✔ Live Webcam Processing

✔ Face Counter Display

✔ Blink Counter Display

✔ Smile Status Display

---

## 👨‍💻 Author

Developed as an AI/ML Computer Vision project using Python and OpenCV to demonstrate real-time facial feature detection and blink analysis.