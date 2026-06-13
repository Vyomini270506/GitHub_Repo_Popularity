🟢 GitHub Repository Popularity Analyzer (ML Project)
📌 Overview

This project uses Machine Learning to analyze GitHub repositories and predict their popularity based on repository metadata such as stars, forks, watchers, issues, and size.

It demonstrates an end-to-end ML pipeline using real-time GitHub API data.

🚀 Features
Fetches real GitHub repository data using GitHub API
Builds a dataset from multiple repositories
Engineers a weighted popularity score
Trains a Random Forest classification model
Predicts whether a repository is Popular ⭐ or Low Popularity ⚠️
Accepts user input for real-time prediction
🧠 Tech Stack
Python 🐍
Pandas
Scikit-learn
Requests (GitHub API)
⚙️ How It Works
1. Data Collection

GitHub API is used to fetch repositories based on a search query (e.g., “machine learning”).

2. Feature Engineering

Each repository is converted into numerical features:

Stars
Forks
Watchers
Open Issues
Size

A custom popularity score is computed using weighted features.

3. Model Training

A Random Forest Classifier is trained to classify repositories as:

1 → Popular
0 → Not Popular
4. Prediction

User inputs a GitHub repo in format:

owner/repository

Example:

pytorch/pytorch

The system fetches live data and predicts popularity.

▶️ Installation & Run
pip install requests pandas scikit-learn

Run the project:

python your_file_name.py
💡 Example Output
Accuracy: 0.92

Feature Importance:
stars: 0.62
forks: 0.21
watchers: 0.10
issues: 0.05
size: 0.02

Enter GitHub repo (owner/repo): pytorch/pytorch

Result:
POPULAR REPOSITORY ⭐
📊 Model Details
Algorithm: Random Forest Classifier
Features: Repository metadata
Target: Popularity label (binary classification)
Dataset: GitHub API (multi-page search results)
📌 Key Insight

This project does not judge code quality directly.
It predicts repository popularity using engagement metrics as a proxy.

🔥 Future Improvements
Add Streamlit web UI
Improve dataset size (1000+ repos)
Deploy using FastAPI + Vercel frontend
Add real-time GitHub search interface
Show feature importance charts
👨‍💻 Author

Built as part of ML learning projects for portfolio development.
