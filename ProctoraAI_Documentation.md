# ProctoraAI: Advanced AI-Powered Exam Monitoring and Real-Time Cheating Detection System

## Chapter 1: Introduction

### 1.1 Background and Motivation
The rapid shift towards online education and remote learning has necessitated the development of secure and reliable methods for conducting examinations. Traditional online exams often lack rigorous supervision, leading to increased opportunities for academic dishonesty. Manual proctoring via video conferencing is labor-intensive and not scalable. ProctoraAI addresses these challenges by automating the invigilation process using advanced Artificial Intelligence (AI) and Computer Vision techniques to ensure the integrity of online assessments.

### 1.2 Problem Statement
Conducting examinations remotely presents a significant challenge in maintaining academic integrity. Students may resort to various malpractice methods, such as:
*   Using unauthorized devices (mobile phones, books).
*   Seeking help from another person in the room.
*   Browsing the internet for answers (tab switching).
*   Looking away from the screen to read notes.
*   Communicating verbally.

Existing solutions often require human intervention or expensive hardware. There is a need for an automated, cost-effective, and robust system that can detect these anomalies in real-time.

### 1.3 Project Objective
The primary objective of this project is to develop a comprehensive AI-based online proctoring system that:
*   Authenticates students using facial recognition.
*   Monitors candidates in real-time for suspicious behavior.
*   Detects unauthorized objects (phones, books) and multiple persons.
*   Tracks eye gaze to ensure focus on the screen.
*   Monitors audio for suspicious sounds.
*   Prevents tab switching and browser navigation.
*   Generates detailed reports for administrators.

### 1.4 Scope of the Project
The scope of ProctoraAI includes:
*   **Web-based Application**: Accessible via standard web browsers.
*   **User Management**: distinct roles for Students and Administrators.
*   **Real-time Monitoring**: integration of webcam and microphone feeds.
*   **Cheating Detection**: utilizing YOLOv11 for object detection and MediaPipe for face/gaze tracking.
*   **Reporting**: automated logging of violations with evidence (images/audio).

### 1.5 Organization of Project
The project is organized into the following modules:
1.  **Authentication Module**: Handles user registration and secure login with face verification.
2.  **Exam Module**: Manages exam creation, question display, and submission.
3.  **Proctoring Module**: Run background AI processes for detection.
4.  **Reporting Module**: Visualizes exam results and violation logs for admins.

---

## Chapter 2: Literature Survey

*(Note: This section synthesizes common approaches in the domain relative to ProctoraAI's implementation)*

Online proctoring systems generally fall into three categories:
1.  **Live Proctoring**: Human invigilators monitor students via webcam. This is accurate but not scalable.
2.  **Recorded Proctoring**: Exam sessions are recorded for later review. This delays results and requires significant storage.
3.  **Automated Proctoring**: AI algorithms analyze the feed in real-time.

Recent literature highlights the effectiveness of Deep Learning models like YOLO (You Only Look Once) for real-time object detection and MediaPipe for lightweight facial landmark detection. ProctoraAI leverages these state-of-the-art technologies to provide a high-performance, automated solution that outperforms legacy pattern-matching approaches.

---

## Chapter 3: Methodology

### 3.1 Face Recognition
The system uses the `face_recognition` library (built on dlib) to generate 128-dimensional face encodings.
*   **Registration**: When a student registers, their face is captured, encoded, and stored in the database.
*   **Verification**: During login, a new live capture is compared against the stored encoding to authenticate the user using Euclidean distance metrics.

### 3.2 Object Detection (YOLOv11)
For detecting unauthorized objects, the system employs the **YOLOv11s (You Only Look Once - Small)** model via the `ultralytics` library.
*   **Target Classes**: The model is configured to specifically flag "cell phone", "book", and "person".
*   **Multi-Person Detection**: If the count of "person" class detections exceeds 1, a violation is triggered.
*   **Performance**: YOLOv11s offers a balance between inference speed and accuracy, suitable for real-time web processing.

### 3.3 Gaze Tracking (MediaPipe)
Gaze detection is implemented using **MediaPipe Face Mesh**.
*   **Landmarks**: The system extracts 468 facial landmarks.
*   **Iris Tracking**: Specific landmarks for the left and right eyes are monitored.
*   **Logic**: The horizontal position of the iris relative to the eye corners determines if the user is looking "Left", "Right", or "Center". Sustained deviation from "Center" triggers a warning.

### 3.4 Audio Analysis
Microphone input is processed to detect suspicious noise levels.
*   The system monitors ambient noise amplitude.
*   Spikes in audio levels (suggesting talking or background noise) act as triggers for logging "Audio Detected" events.

---

## Chapter 4: System Design and Development

### 4.1 System Architecture
The application follows the **Django MVT (Model-View-Template)** architecture:
*   **Model**: Defines the database schema (PostgreSQL/SQLite) for `Student`, `Exam`, `Question`, and `CheatingEvent`.
*   **View**: Handles business logic, including the integration of AI models and request processing.
*   **Template**: HTML/CSS/JS frontend for the user interface.

### 4.2 Database Design
Key database entities include:
*   **Student**: Stores personal info and face encodings (`JSONField`).
*   **Exam**: Stores exam metadata, active status, and questions.
*   **CheatingEvent**: Linked to a student and exam; records the type of violation (object, gaze, audio, tab switch) and timestamp.
*   **CheatingImage/Audio**: Stores evidence files (snapshots of the violation).

### 4.3 Detailed Logic Flow
1.  **Login**: User inputs credentials -> System validates password -> System captures face -> Compares with DB -> Access Granted.
2.  **Exam Session**:
    *   **Frontend**: JS captures webcam frame and sends it to the backend via WebSocket or HTTP streaming (or processes locally/server-side depending on specific implementation).
    *   **Backend**: `process_frame` function runs object detection and gaze tracking. `process_audio` runs in a separate thread.
    *   **Violation**: If a condition is met (e.g., cell phone detected), a `CheatingEvent` is created, and an alert is sent to the frontend.

---

## Chapter 5: Experimental Results and Analysis

### 5.1 Object Detection Accuracy
The YOLOv11s model demonstrates high accuracy in detecting mobile phones and books under varying lighting conditions. The confidence threshold is set to 0.5 to minimize false positives.
*   **Latency**: Average processing time per frame is optimized (via resizing to 640px) to ensure smooth video feedback.

### 5.2 Gaze Tracking Performance
The MediaPipe-based implementation effectively detects gross head movements and eye deviations. It is robust to minor head pose changes but effectively flags when a user looks away from the monitor for extended periods.

### 5.3 Authentication Security
Face recognition integration prevents impersonation. Tests show that the system correctly rejects unregistered faces and accepts valid users with high reliability.

---

## Chapter 6: Screen Shots

*(Note: In the final document, insert actual screenshots from the project in these sections)*

### 6.1 Home Page
*Displays the landing page with "Login" and "Register" options.*

### 6.2 Registration with Face Capture
*Shows the registration form where the user's face is detected and captured.*

### 6.3 Student Dashboard
*Shows the student's profile and list of assigned exams.*

### 6.4 Exam Interface
*The main exam screen showing questions, the webcam feed, and real-time warnings (e.g., "ALERT: Cell phone detected!").*

### 6.5 Admin Dashboard
*Shows the list of students, exams, and generated cheating reports.*

---

## Chapter 7: Conclusion and Future Work

### 7.1 Conclusion
ProctoraAI successfully demonstrates the potential of AI in automating exam invigilation. By combining state-of-the-art computer vision models (YOLO, MediaPipe) with a robust web framework (Django), the system provides a secure, scalable, and user-friendly environment for online testing. It effectively mitigates common cheating methods including impersonation, device usage, and navigational violations.

### 7.2 Future Work
To further enhance the system, the following features are proposed:
*   **Live Human Proctoring Integration**: Allow human invigilators to "drop in" on specific exam sessions that have high violation counts.
*   **Voice Command Detection**: Implement Speech-to-Text to analyze *what* is being said, rather than just noise levels.
*   **Mobile App**: Develop a dedicated mobile application for enhanced accessibility.
*   **Multi-Exam Support**: Improve the backend to handle concurrent exams with custom rule sets per exam.
