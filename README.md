# 📌 GitHub Repository Popularity Predictor

An end-to-end Machine Learning system that analyzes GitHub repositories using real-time API data and predicts whether a repository is **Popular ⭐** or **Low Popularity ⚠️** based on live engagement metrics.

📊 This project demonstrates real-world ML pipeline design using live data streaming, custom feature engineering, and robust classification models.

---

## 🎯 Key Features

* **🔍 Live Data Fetching:** Instantly queries the official GitHub API.
* **📊 Automated Dataset Building:** Aggregates and compiles datasets across multiple search result pages.
* **🧠 Custom Feature Engineering:** Implements a specialized algorithmic popularity scoring system.
* **🤖 Random Forest Classifier:** Utilizes an optimized ensemble model for robust binary classification.
* **⚡ Real-Time Predictions:** Enter any `owner/repo` string to get an instant prediction.
* **📈 Feature Importance Insights:** Provides transparent model breakdown to see what drives a repo's success.

---

## 🧠 How It Works

```mermaid
graph LR
    A[GitHub API] --> B[Data Collection]
    B --> C[Feature Engineering]
    C --> D[ML Model Training]
    D --> E[Real-Time Prediction]
