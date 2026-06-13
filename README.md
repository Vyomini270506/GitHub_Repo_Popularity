# 🚀 GitHub Repository Popularity Analyzer

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Machine Learning](https://img.shields.io/badge/ML-RandomForest-green.svg)
![GitHub API](https://img.shields.io/badge/API-GitHub-black.svg)
![Status](https://img.shields.io/badge/Project-Completed-brightgreen.svg)

---

## 📌 Overview

This project is a Machine Learning system that analyzes GitHub repositories using real-time API data and predicts whether a repository is **Popular ⭐ or Not Popular ⚠️**.

It uses an end-to-end ML pipeline including data collection, feature engineering, model training, and prediction.

---

## 🎯 Features

- Fetches real GitHub repositories using GitHub API  
- Builds dataset dynamically  
- Uses repository metrics:
  - Stars ⭐  
  - Forks 🍴  
  - Watchers 👀  
  - Open Issues 🐞  
  - Size 📦  
- Trains Random Forest Classifier  
- Predicts repository popularity in real-time  
- Shows feature importance  

---

## 🧠 How It Works

GitHub API → Data Collection → Feature Engineering → ML Model → Prediction

---

## 🧮 Popularity Score Logic

Popularity Score =  
0.6 × Stars +  
0.25 × Forks +  
0.1 × Watchers −  
0.2 × Issues  

---

## 🤖 Model Details

- Algorithm: Random Forest Classifier  
- Type: Supervised Learning (Binary Classification)  
- Output:
  - 1 → Popular ⭐  
  - 0 → Not Popular ⚠️  

---

## ⚙️ Installation

```bash
pip install requests pandas scikit-learn
