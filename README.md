# 🛡️ Sentinel - Real-Time AI Security Monitoring System

An end-to-end AI-powered system that monitors web server logs in real-time, detects malicious requests using Machine Learning, and automatically triggers alerts and response actions.

---

## 🚀 Features

* 🔍 Real-time monitoring of NGINX access logs
* 🤖 ML-based attack detection (SQL Injection, XSS, etc.)
* ⚡ Automated IP blocking using NGINX rules
* 📧 Email alert system for security incidents
* 📊 Live dashboard using Streamlit
* 📈 Attack analytics and visualization

---

## 🧠 Tech Stack

* Python
* TensorFlow / Keras
* NLP (Tokenizer-based preprocessing)
* NGINX (Log generation & blocking)
* Streamlit (Dashboard UI)
* JSON (Metrics storage)

---

## 📊 Dashboard Preview

<img src="assets/dashboard.png" width="100%">

---

## 🚨 Attack Detection (Console Output)

<img src="assets/console.png" width="100%">

---

## 📧 Email Alert System

<img src="assets/email.png" width="100%">

---

## ⚙️ System Architecture

```
User Request → NGINX → access.log → ML Model → Detection
                                         ↓
                          Alert + IP Block + Dashboard Update
```

---

## ▶️ How to Run the Project

### 1️⃣ Start NGINX

```bash
cd D:\nginx\nginx-1.29.5
nginx.exe
```

---

### 2️⃣ Run Monitoring System

```bash
python -m src.realtime_monitor
```

---

### 3️⃣ Run Dashboard

```bash
streamlit run src/dashboard.py
```

---

### 4️⃣ Open Dashboard

```
http://localhost:8501
```

---

## 🧪 Testing (Simulate Attacks)

```bash
curl "http://localhost/?id=1 OR 1=1"
curl "http://localhost/?search=<script>alert(1)</script>"
curl "http://localhost/products?id=10"
```

---

## 📁 Project Structure

```
SentinalLog/
│
├── src/
│   ├── realtime_monitor.py
│   ├── dashboard.py
│   ├── email_alert.py
│   ├── tokenizer.pkl
│   ├── best_sentinel_model.keras
│
├── data/
│   └── metrics.json
│
├── assets/
│   ├── dashboard.png
│   ├── console.png
│   ├── email.png
│
├── .env
├── .gitignore
├── requirements.txt
```

---

## 🔐 Security

Sensitive credentials (email/password) are stored using environment variables (`.env`) and are NOT included in this repository.

---

## 📌 Key Highlights

* Built a real-time ML pipeline for security monitoring
* Integrated AI model with live server logs
* Designed automated response system (blocking + alerts)
* Developed interactive dashboard for monitoring

---

## 🚀 Future Improvements

* 📈 Time-series attack visualization
* 🌍 IP geolocation tracking
* 🔴 Real-time alert animations
* ☁️ Cloud deployment

---

## 👩‍💻 Author

**Sanjana Kamat**

* GitHub: https://github.com/SA123nJaNa1234
* LinkedIn: https://www.linkedin.com/in/sanjana-kamat-a40a472a4

---

⭐ If you like this project, consider giving it a star!
