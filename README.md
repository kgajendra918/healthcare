# 🏥 HealthCare Consultancy and Online System

A web-based healthcare platform that connects patients with doctors and provides online healthcare services such as doctor consultation, appointment booking, prescriptions, payment tracking, live consultation, and an AI-powered symptom checker.

The project is built using **Python Flask, SQLite, HTML, CSS, JavaScript, and Groq AI**.

---

## 📌 Project Overview

The **HealthCare Consultancy and Online System** is designed to make healthcare services more accessible and convenient.

Patients can:

* 👤 Create an account and log in
* 🩺 Browse available doctors
* 🔎 Search doctors by name or specialization
* 📅 Book doctor appointments
* 💳 Track appointment payment status
* ❌ Cancel appointments
* 📄 View prescriptions
* 🤖 Use an AI Symptom Checker
* 🎥 Start live/video consultations with available doctors

Doctors can:

* 🩺 Log in to their doctor account
* 📋 View patient appointments
* ✅ Confirm appointments
* ❌ Cancel appointments
* ✏️ Write prescriptions
* 👀 Manage patient consultations

---

## ✨ Main Features

### 👤 Patient Features

#### User Registration & Login

Patients can register and securely log in to the healthcare platform.

#### 🩺 Doctor Search

Patients can search doctors based on:

* Doctor name
* Medical specialization

#### 📅 Appointment Booking

Patients can book appointments by selecting:

* Doctor
* Date
* Time

The system also performs appointment validation to prevent invalid or conflicting bookings.

#### 💳 Payment Status

Each appointment contains a separate payment column showing:

* `Unpaid`
* `Paid ✅`

The payment system can be extended with a real payment gateway in the future.

#### 📄 Prescription

After a doctor confirms an appointment, the doctor can write a prescription.

Patients can then view the prescription from their **My Appointments** page.

#### 🎥 Live Consultation

Patients can start a live consultation when a doctor is available.

The project contains a video consultation feature that can be extended into a complete WebRTC-based video calling system.

---

## 🤖 AI Symptom Checker

The platform includes an **AI-powered Symptom Checker**.

Patients can enter symptoms such as:

> "I have fever, headache and body pain."

The AI analyzes the symptoms and provides general health guidance, possible areas of concern, and suggestions about which type of doctor/specialist may be appropriate.

The AI functionality is integrated using **Groq API**.

### ⚠️ Important Medical Disclaimer

The AI Symptom Checker is intended only for **general informational and educational purposes**.

It does not replace a qualified doctor or professional medical diagnosis.

Users should consult a qualified healthcare professional for diagnosis, treatment, emergencies, or serious symptoms.

---

## 🏥 Medical Specialties

The platform provides information about different healthcare specialties, including:

* 🩺 Urology
* 🦴 Orthopaedics
* 🧠 Neurology
* 🧴 Dermatology
* 🍽️ Gastroenterology
* 🦷 Dentistry
* 🫁 Pulmonology
* 🧪 Endocrinology
* 👂 ENT
* 👁️ Ophthalmology

---

## 👨‍⚕️ Doctor Features

Doctors have a separate login system.

After logging in, doctors can access their appointment dashboard.

### Doctor Dashboard

Doctors can:

1. View patient appointments
2. Check patient details
3. Confirm pending appointments
4. Cancel appointments
5. Write prescriptions
6. Manage consultations

---

## 🧾 Appointment Flow

```text
Patient
   │
   ▼
Register / Login
   │
   ▼
Browse Doctors
   │
   ▼
Select Doctor
   │
   ▼
Book Appointment
   │
   ▼
Appointment Created
   │
   ▼
Doctor Reviews Appointment
   │
   ├── Cancel
   │
   └── Confirm
          │
          ▼
     Prescription
          │
          ▼
      Patient Views
```

---

## 🤖 AI Symptom Checker Flow

```text
Patient
   │
   ▼
AI Symptom Checker
   │
   ▼
Enter Symptoms
   │
   ▼
Groq AI
   │
   ▼
AI Analysis
   │
   ▼
General Health Guidance
   │
   ▼
Suggested Specialist
```

---

## 🛠️ Technologies Used

### Backend

* Python
* Flask
* SQLite
* Jinja2

### Frontend

* HTML5
* CSS3
* JavaScript
* Google Fonts

### AI

* Groq API
* Large Language Model

### Database

* SQLite3

### Development Tools

* VS Code
* Anaconda / Python
* Git
* GitHub

---

## 📂 Project Structure

```text
Online System/
│
├── app.py
│
├── database.db
│
├── templates/
│   ├── index.html
│   ├── doctors.html
│   ├── consult.html
│   ├── my_appointments.html
│   ├── doctor_appointments.html
│   ├── ai_checker.html
│   ├── ai_result.html
│   ├── login.html
│   ├── register.html
│   └── ...
│
├── static/
│   ├── logo.png
│   ├── banner.jpg
│   ├── doc1.jpg
│   ├── doc2.jpg
│   └── ...
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project

```bash
cd "Online System"
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

### Windows PowerShell

```powershell
venv\Scripts\Activate.ps1
```

### Windows CMD

```cmd
venv\Scripts\activate
```

---

## 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not available, install the main dependencies:

```bash
pip install flask
```

For the AI functionality:

```bash
pip install groq
```

---

## 🔑 Groq API Configuration

The AI Symptom Checker requires a Groq API key.

Create an environment variable instead of directly putting the API key inside `app.py`.

### Windows PowerShell

```powershell
$env:GROQ_API_KEY="YOUR_GROQ_API_KEY"
```

Then run:

```bash
python app.py
```

### ⚠️ Never upload your API key to GitHub.

Use environment variables and add `.env` to `.gitignore` if you use a `.env` file.

---

## ▶️ Run the Application

Start the Flask server:

```bash
python app.py
```

The application will normally be available at:

```text
http://127.0.0.1:5000/
```

Open the address in your browser.

---

## 🔐 Security

The project includes basic security practices such as:

* Session-based authentication
* Password hashing
* Appointment validation
* Login protection
* API key protection through environment variables

For production deployment, additional security measures should be implemented.

---

## 🚀 Future Enhancements

The project can be extended with:

* 🧠 Advanced AI health assistant
* 🎥 Real-time WebRTC video consultation
* 💊 Medicine information assistant
* 📊 Patient health dashboard
* 📈 Health report analysis
* 🩻 AI-assisted medical image analysis
* 🔔 Appointment notifications
* 📱 Mobile application
* 💳 Real payment gateway
* 🔐 Two-factor authentication
* ☁️ Cloud deployment
* 🗣️ Voice-based AI health assistant
* 🌐 Multi-language healthcare assistant

---

## 🎯 Project Objective

The main objective of this project is to create a **simple, accessible, and technology-driven healthcare platform** where patients can easily connect with doctors and access basic digital healthcare services.

The integration of AI provides an additional layer of assistance by helping users understand their symptoms and identify the appropriate healthcare specialty to consult.

---

## 👨‍💻 Developer

**Gajendra K**

B.Tech – Computer Science and Engineering

### Skills Used

* Python
* Flask
* SQLite
* HTML
* CSS
* JavaScript
* AI / LLM Integration
* Git & GitHub

---

## 📜 Disclaimer

This project is developed for **educational and demonstration purposes**.

The AI-generated information should not be considered a medical diagnosis or professional medical advice.

For medical emergencies or serious health concerns, users should contact qualified healthcare professionals or emergency services.

---

## ⭐ If You Like This Project

If you find this project useful, consider giving the repository a ⭐ on GitHub.
