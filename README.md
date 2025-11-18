# Career Awareness Drive – Streamlit App

A lightweight, user-friendly Streamlit application developed as part of a **CSP (Community Service Project)** aimed at promoting **Career Awareness in Government Schools**. The app helps teachers, volunteers, and students explore careers, take aptitude quizzes, manage events, and track participation — all in a simple interface suitable for low-resource environments.

---

## 🚀 Features

### **1. Home Dashboard**

* Introduction to the project
* Add sample students/events
* Reset all stored data

### **2. Career Library**

* Browse **12+ career options** across different fields
* View detailed information: sector, qualification, skills
* Download printable career summaries (TXT)

### **3. Students Module**

* Add individual students
* Bulk upload students via CSV
* Conduct a **14-question aptitude quiz**
* Automatically generate top career suggestions
* View and export student lists

### **4. Events & Attendance**

* Create events (career talks, workshops, seminars)
* Assign event codes for attendance verification
* Mark attendance for students
* Export attendance as CSV

### **5. Reports & Analytics**

* Summary of total students, events, and assessments
* Career interest trends
* Data tables for evaluation

---

## 🎯 Purpose of the Project

This app was created to support a **Career Awareness Drive** for students in government schools. It aims to:

* Introduce diverse career paths
* Provide simple aptitude-based guidance
* Assist teachers in managing participation
* Encourage students to explore interests and opportunities

The app is fully self-contained (uses Streamlit session state), making it ideal for schools with limited technical resources.

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit** – UI framework
* **Pandas** – CSV handling and data management

No external database is required; data resets when the session restarts.
