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
---

Here is the complete, fully restored version of your README. It looks like the content after the Mermaid diagram was completely cut off in your file editor.Copy and paste this entire block into your README.md to fix it:Markdown# 📌 GitHub Repository Popularity Predictor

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
1️⃣ Data CollectionThe system fetches structured repository data dynamically using the GitHub Search API endpoint:https://api.github.com/search/repositories2️⃣ Features Extracted⭐ Stars: Overall appreciation and bookmarking.🍴 Forks: Code adaptation and community ecosystem growth.👀 Watchers: Explicit project monitoring and engagement interest.🐞 Issues: Outstanding bug reports or feature requests.📦 Size: Total codebase disk footprint.3️⃣ Label Creation & FormulaTo train the classifier, a weighted baseline score is engineered:$$\text{Popularity Score} = (0.6 \times \text{Stars}) + (0.25 \times \text{Forks}) + (0.10 \times \text{Watchers}) - (0.20 \times \text{Issues})$$🤖 Machine Learning CoreAlgorithm: Random Forest ClassifierTask: Binary ClassificationTarget Outputs:1 $\rightarrow$ Popular Repository ⭐0 $\rightarrow$ Low Popularity Repository ⚠️📦 Installation & SetupEnsure you have Python installed, then clone the repository and install the required dependencies:Bashpip install requests pandas scikit-learn
▶️ How to RunExecute the main script to train the model and start testing repositories:Bashpython github_popularity.py
🧪 Example Execution & OutputInput Prompt:PlaintextEnter GitHub repo (owner/repo): pytorch/pytorch
Model Output:PlaintextEvaluation Accuracy: 0.92

Feature Importance Weights:
- stars:    0.62
- forks:    0.21
- watchers: 0.10
- issues:   0.05
- size:     0.02

Result Prediction:
🔥 POPULAR REPOSITORY ⭐
📊 Feature Importance BreakdownThe trained Random Forest model heavily weights features based on community impact:Stars (Highest Importance): Serves as the primary direct signal of developer sentiment.Forks: Strong indicator of active code usage and reliance.Watchers: Shows long-term interest retention.Issues: Acts as a balanced negative drag on the absolute popularity score when excessive.💡 Future Improvements[ ] 🌐 Streamlit Web UI: Build a clean graphical interface.[ ] 📊 Interactive Dashboards: Integrate Plotly graphs for feature analysis.[ ] 🚀 Cloud Deployment: Host the system on Vercel or Render.[ ] 📈 Deep Data Aggregation: Scale the dataset footprint beyond 1000+ repositories.👨‍💻 AuthorBuilt with 💻 as part of an ML Learning Portfolio.
