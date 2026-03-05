# Smart ML-Based Decision Support System for Missing Children Detection

## Overview

The **Smart ML-Based Decision Support System for Missing Children Detection** is an AI-powered web application designed to help authorities identify and locate missing children efficiently. The system uses **facial recognition and machine learning techniques** to compare uploaded images with registered records in the database.

The goal of the system is to **reduce manual effort, improve identification accuracy, and speed up the process of locating missing children**.

This system can assist **police departments, NGOs, and child protection agencies** in detecting potential matches quickly.

---

# Key Features

### 1. Child Registration

Authorities can register missing children by providing:

* Child name
* Last known location
* Multiple images

Images are processed using a **face embedding model** to generate facial feature vectors.

---

### 2. AI Face Matching

Users can upload an image of a suspected missing child.
The system will:

* Detect the face
* Extract facial embeddings
* Compare them with stored embeddings
* Return the closest match with a confidence score

---

### 3. Police Alert System

When a new child is registered, the system generates a **police alert notification**.

Alerts include:

* Child name
* Location
* Timestamp

---

### 4. Match History

All detected matches are stored in a **history log** containing:

* Matched child name
* Confidence score
* Date and time of detection

---

### 5. Dashboard Interface

The system includes a web-based dashboard with:

* Missing child registration form
* Face matching system
* Registered children database
* Alerts table
* Match history log

---

### 6. City Auto-Suggestion

The location field includes **city autocomplete** to improve data accuracy and reduce manual errors.

---

# System Architecture

The system consists of the following main components:

Frontend

* HTML
* Bootstrap
* JavaScript

Backend

* Python
* Flask Web Framework

Machine Learning

* Face Embedding Extraction
* Cosine Similarity Matching

Data Storage

* JSON Database

---

# Project Structure

missing-children-detection

app.py
database.json
match_history.json
requirements.txt
README.md

templates/
    index.html

static/
    uploads/

utils/
    face_engine.py
    alert_system.py
    cities.py

---

# Technologies Used

Backend

* Python
* Flask

Frontend

* HTML5
* Bootstrap
* JavaScript

Machine Learning

* Face Recognition Model
* TensorFlow
* OpenCV

Data Handling

* JSON Storage

Version Control

* Git
* GitHub

---

# Installation Guide

## 1. Clone the Repository

git clone https://github.com/lasyagovindwar/missing-children-detection.git

cd missing-children-detection

---

## 2. Create Virtual Environment

python -m venv venv

Activate environment:

Windows

venv\Scripts\activate

Mac/Linux

source venv/bin/activate

---

## 3. Install Dependencies

pip install -r requirements.txt

---

## 4. Run the Application

python app.py

---

## 5. Open in Browser

http://127.0.0.1:5000

---

# Example Workflow

Step 1
Police registers a missing child with images.

Step 2
System extracts face embeddings and stores them.

Step 3
Authorities upload a suspicious image.

Step 4
AI compares embeddings with the database.

Step 5
System returns the closest match with confidence score.

Step 6
Match result is logged in history.

---

# Future Improvements

The system can be enhanced with:

* Real-time CCTV face detection
* Mobile application integration
* Cloud database storage
* Multi-city police network alerts
* Geo-location based tracking
* Deep learning model improvements
* Automated case report generation

---

# Use Cases

Police departments
Child protection agencies
NGOs working on missing children cases
Smart city surveillance systems

---

# Limitations

* Accuracy depends on image quality
* Requires clear face detection
* Currently uses JSON storage instead of a database

---

---

# License

This project is created for **educational and research purposes**.
