# 🎓 Student Placement Prediction System

### 📌 Project Overview

The Student Placement Prediction System is a Machine Learning-based web application developed using Python and Flask. It predicts whether a student is likely to get placed based on academic performance, technical skills, internships, projects, and other placement-related attributes.

The system uses a Support Vector Classifier (SVC) algorithm to perform placement classification through an interactive web interface.

---

### 🎯 Objectives

- Predict students' placement status using Machine Learning.
- Analyze academic and skill-related factors.
- Build an interactive and user-friendly web application.
- Help students understand factors related to placement opportunities.

---

### 📊 Dataset Information

- **Dataset Source:** Kaggle
- **Total Records:** 100,000
- **Original Columns:** 17
- **Target Variable:** placement_status
- **Removed Column:** salary_package_lpa

The dataset includes information such as:

- Branch
- College Tier
- CGPA
- Backlogs
- Coding Skills
- DSA Score
- Aptitude Score
- Communication Skills
- ML Knowledge
- System Design
- Internships
- Projects Count
- Certifications
- Hackathons
- Extracurricular Activities

---

### 🤖 Machine Learning Algorithm

**Support Vector Classifier (SVC)**

SVC is used to classify students based on their academic and skill-related information and predict their placement status.

**Model Accuracy:** 62.59%

---

### 🛠️ Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- NumPy
- HTML
- CSS
- JavaScript
- Jupyter Notebook

---

### 📂 Project Structure

```text
Student-Placement-Prediction/
│
├── app.py
├── classification.ipynb
├── prediction-svc-model.pkl
├── prediction-lb.pkl
├── report.pdf
├── README.md
│
├── templates/
│
└── static/
```

---

### ⚙️ Installation and Execution

**Step 1: Clone the repository**

```bash
git clone https://github.com/NethraK28/Student-Placement-Prediction.git
```

**Step 2: Open the project folder**

```bash
cd Student-Placement-Prediction
```

**Step 3: Install the required libraries**

```bash
pip install flask pandas numpy scikit-learn
```

**Step 4: Run the Flask application**

```bash
python app.py
```

**Step 5: Open the application**

Open your browser and visit:

http://127.0.0.1:5000/

---

### 👩‍💻 Project Developed By

This project was collaboratively developed by:

1. **Nethravathi**
2. **Ashitha**
3. **Uma**

**Project Guide:** Ms. Nakshitha

**Course:** Bachelor of Computer Applications (BCA)

**College:** SMS College, Brahmavar

**Academic Year:** 2026–2027
---

### 🚀 Conclusion

The Student Placement Prediction System demonstrates how Machine Learning can be used to analyze student information and predict placement status through an interactive web application.
