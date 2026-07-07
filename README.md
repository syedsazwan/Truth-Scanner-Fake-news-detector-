# Fake News Detector 📰

A complete end-to-end production-ready project that classifies news articles as FAKE or REAL.
This application features a separated architecture with a **FastAPI backend** handling Machine Learning and a **Streamlit frontend** handling the UI.

## 🚀 Architecture
- **Backend (FastAPI)**: Serves prediction endpoints `/predict` and `/predict_batch`. Handles the NLP pipeline and Model inference.
- **Frontend (Streamlit)**: Web interface that communicates with the backend via REST API.

## 📁 Project Structure

```
fake-news-detector/
├── backend/
│   ├── main.py        (FastAPI Application Entrypoint)
│   ├── src/           (ML and NLP logic like preprocess.py, train.py, predict.py)
│   ├── models/        (Saved Weights and Vectorizers)
│   └── data/          (Datasets generated for training)
├── frontend/
│   └── app.py         (Streamlit Web Application UI)
├── requirements.txt
└── README.md
```

## ⚙️ How to Run

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Everything (Easiest Way)
Just run the `run.py` script in the root directory. This will start both the Backend and Frontend automatically and open the app in your browser.
```bash
python run.py
```

### 3. Run Manually (Separate Terminals)
If you prefer to run them separately:

**Backend API:**
```bash
cd backend
uvicorn main:app --reload
```

**Frontend App:**
```bash
cd frontend
streamlit run app.py
```


## 🧠 Technologies Used
- **Backend**: FastAPI, Uvicorn, Scikit-Learn, NLTK, Pandas.
- **Frontend**: Streamlit, Requests.
