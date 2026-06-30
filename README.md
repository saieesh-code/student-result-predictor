
# 🎓 Student Result Predictor

This project is a **Machine Learning web application** built using Streamlit that predicts student performance based on academic and lifestyle factors such as study hours, attendance, sleep, and previous scores.

It also includes a dashboard with visual insights from the dataset.

---

## 🚀 Features

- 🎯 Predict student scores using a trained ML model  
- 📊 Interactive dashboard with data visualization  
- 🔥 Correlation heatmap analysis  
- 📚 Study hours vs performance visualization  
- 📈 Feature importance chart  
- 🖥️ Simple and interactive Streamlit web UI  

---

## 🛠 Tech Stack

- Python  
- Pandas  
- NumPy  
- Scikit-learn  
- Matplotlib  
- Streamlit  
- Joblib  
- OpenPyXL  

---

## 📁 Project Structure

```text
student result predictor/
│── app.py                  # Streamlit web application
│── student_predictor.py    # Model training script (if included)
│── student_model.pkl       # Trained machine learning model
│── student_data_1200.xlsx  # Dataset used for training/testing
│── README.md               # Project documentation
````

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/saieesh-code/student-result-predictor.git
cd student-result-predictor
```

OR download and extract the ZIP file.

---

### 2️⃣ Create a virtual environment (recommended)

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install dependencies

```bash
pip install streamlit pandas numpy scikit-learn matplotlib joblib openpyxl
```

---

### 4️⃣ Run the application

```bash
streamlit run app.py
```

If it doesn't work:

```bash
python -m streamlit run app.py
```

---

## 🌐 Open in Browser

After running the app, open:

```
http://localhost:8501
```

---

## ⚠️ Troubleshooting

### ❌ Module not found error

```bash
pip install package_name
```

---

### ❌ Streamlit command not found

```bash
python -m streamlit run app.py
```

---

### ❌ Python 3.13 issues

If you face dependency issues, use **Python 3.10 or 3.11** for best compatibility.

---

## 📊 Example Inputs

* Study Hours: 5–10
* Previous Score: 60–90
* Sleep Hours: 6–8
* Attendance: 75–95%
* Assignments: 70–90%

---

## 🎯 Output

The model predicts the expected student score and provides feedback:

* 🔥 Excellent performance
* 👍 Good performance
* ⚠️ Needs improvement

---

## 👨‍💻 Author

Student Machine Learning Project
Built using Streamlit + Scikit-learn


