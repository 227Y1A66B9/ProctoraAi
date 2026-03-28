# 🎓 ProctoraAI - Advanced AI-Powered Exam Monitoring System

## 🚀 Overview
ProctoraAI is an AI-based online exam proctoring system designed to monitor candidates in real-time and detect suspicious activities during examinations. It ensures fairness, integrity, and automation in online assessments using computer vision and machine learning.

---

## 🎯 Features

- 👁️ Face Detection & Recognition  
- 🚫 Multiple Person Detection  
- 📱 Mobile Phone Detection  
- 😴 Eye Tracking (Drowsiness Detection)  
- 🔊 Audio Monitoring (Background noise detection)  
- ⚠️ Real-time Cheating Alerts  
- 📊 Logging & Risk Analysis  

---

## 🧠 Technologies Used

- Python  
- OpenCV  
- Machine Learning  
- Deep Learning (optional extensions)  
- Flask (for web interface)  
- NumPy, Pandas  

---

## 🏗️ System Architecture

1. User starts exam through web interface  
2. Camera and microphone access enabled  
3. AI models monitor candidate continuously  
4. Suspicious activities detected  
5. Alerts generated and logged  
6. Final report generated  

---

## 📂 Project Structure
ProctoraAI/
│── models/ # Trained ML models
│── src/ # Core logic files
│── static/ # CSS, JS, frontend files
│── templates/ # HTML pages
│── app.py # Main Flask app
│── requirements.txt # Dependencies
│── README.md # Project documentation


---

## ⚙️ Installation & Setup

### Step 1: Clone the Repository
```bash
git clone https://github.com/227Y1A66B9/ProctoraAi.git
cd ProctoraAi

**Step 2: Install Dependencies**
pip install -r requirements.txt
**Step 3: Run the Application**
python app.py
**Step 4: Open in Browser**
http://127.0.0.1:5000/
