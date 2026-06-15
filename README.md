# 🏥 MediPredict AI — Complete Disease Prediction System

A full-stack AI-powered disease prediction web application built entirely in Python using Streamlit.

---

## 📁 Project Structure

```
disease_prediction/
│
├── app.py                    # Main application (run this file)
├── requirements.txt          # Python dependencies
├── README.md                 # This file
│
├── data/
│   ├── __init__.py
│   ├── disease_data.py       # Disease database + prediction algorithm
│   ├── users.json            # Auto-created: user accounts storage
│   └── prediction_history.json  # Auto-created: prediction history
│
└── utils/
    ├── __init__.py
    ├── auth.py               # Authentication (login/register/sessions)
    └── pdf_generator.py      # PDF report generation
```

---

## ✅ Features

| Feature | Description |
|---|---|
| 🔐 User Authentication | Register, login, sessions |
| 🔬 Disease Prediction | AI symptom matching with confidence scores |
| 🩺 Symptom Multiselect | Search and select from 35+ symptoms |
| 📊 Confidence Scores | Visual confidence bars and charts |
| 📋 Disease Details | Description, causes, precautions |
| 💊 Medicines | Recommended medications per disease |
| 🥗 Diet Suggestions | Tailored food recommendations |
| 📅 Prediction History | Searchable personal history |
| 👑 Admin Dashboard | Manage users, view all records |
| 🔍 Search Records | Search patients and predictions |
| 📈 Data Visualization | Heatmaps, pie charts, bar charts |
| 🤖 AI Medical Chatbot | Disease-aware conversational assistant |
| 🎤 Voice Input | Browser voice typing support |
| 📄 PDF Reports | Downloadable professional reports |
| 📱 Responsive Design | Works on desktop and mobile |
| ⚠️ Error Handling | Full validation and error messages |
| 🎨 Professional UI | Dark medical dashboard theme |
| 📦 No ML Required | Works without scikit-learn or ML models |

---

## 🚀 HOW TO RUN THE PROJECT

### Step 1: Install Python
Make sure you have Python 3.8 or newer.
Check with: `python --version`
Download from: https://www.python.org/downloads/

### Step 2: Download/Create the Project
Create a folder called `disease_prediction` and place all the files inside it as shown in the structure above.

### Step 3: Open Terminal / Command Prompt
Navigate to the project folder:
```bash
cd path/to/disease_prediction
```

### Step 4: (Optional but Recommended) Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate it:
# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate
```

### Step 5: Install Dependencies
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install streamlit plotly pandas reportlab
```

### Step 6: Run the Application
```bash
streamlit run app.py
```

### Step 7: Open in Browser
The app will automatically open at: **http://localhost:8501**

---

## 🔑 Default Login Credentials

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `admin123` |

You can also click **"Quick Demo"** on the login page.

---

## 🏥 15 Diseases in the Database

1. Flu (Influenza)
2. Common Cold
3. Diabetes
4. Hypertension
5. Malaria
6. Pneumonia
7. Gastroenteritis
8. Dengue Fever
9. Migraine
10. Asthma
11. Typhoid
12. Anemia
13. COVID-19
14. Arthritis
15. Chickenpox

---

## 🎯 How the Prediction Works

The AI uses a **weighted symptom matching algorithm**:

1. User selects symptoms from a list of 35+ symptoms
2. System compares selected symptoms against each disease's known symptoms
3. Calculates **F1-score** (harmonic mean of precision and recall)
4. Confidence = 60% F1-score + 40% recall (how many of the disease symptoms match)
5. Returns top 5 diseases sorted by confidence score

---

## 🛠️ Troubleshooting

### Problem: `streamlit: command not found`
**Solution:** Make sure pip install worked, or use `python -m streamlit run app.py`

### Problem: `ModuleNotFoundError: No module named 'plotly'`
**Solution:** Run `pip install plotly`

### Problem: `ModuleNotFoundError: No module named 'reportlab'`
**Solution:** Run `pip install reportlab`
(PDF reports will fall back to text format without this)

### Problem: Port already in use
**Solution:** Run `streamlit run app.py --server.port 8502`

### Problem: App not loading after login
**Solution:** Hard refresh the browser (Ctrl+Shift+R or Cmd+Shift+R)

---

## 📦 Dependencies Explained

| Package | Why We Need It |
|---|---|
| `streamlit` | Creates the entire web UI with Python |
| `plotly` | Interactive charts and visualizations |
| `pandas` | Data handling for tables and exports |
| `reportlab` | PDF report generation |

---

## ⚕️ Medical Disclaimer

> This system is for **educational and informational purposes only**. It does NOT provide real medical diagnosis. Always consult a qualified healthcare professional for medical advice, diagnosis, or treatment.

---

## 👨‍💻 For Beginners: Understanding the Code

### `app.py` — Main File
- Sets up the Streamlit page
- Contains CSS styling
- Has all page functions (login, predict, history, chatbot, admin)
- `main()` function is the entry point

### `data/disease_data.py` — Disease Database  
- `DISEASE_DATA` dictionary contains all 15 diseases
- Each disease has: symptoms, description, causes, precautions, medicines, diet
- `predict_disease()` function implements the matching algorithm

### `utils/auth.py` — Authentication
- Uses JSON files as a simple database
- Passwords stored as SHA-256 hashes (secure)
- `register_user()` and `login_user()` handle accounts

### `utils/pdf_generator.py` — PDF Reports
- Uses ReportLab library to create professional PDFs
- Falls back to plain text if ReportLab not installed

---

Made with ❤️ using Python + Streamlit
