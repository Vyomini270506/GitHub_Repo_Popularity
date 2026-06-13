import requests
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

# -----------------------------
# 1. COLLECT BIGGER DATASET
# -----------------------------
rows = []

# fetch multiple pages for better dataset
for page in range(1, 5):  # 4 pages × 30 = ~120 repos
    url = f"https://api.github.com/search/repositories?q=machine+learning&sort=stars&order=desc&page={page}"
    data = requests.get(url).json()["items"]

    for repo in data:
        rows.append({
            "stars": repo["stargazers_count"],
            "forks": repo["forks_count"],
            "issues": repo["open_issues_count"],
            "watchers": repo["watchers_count"],
            "size": repo["size"]
        })

df = pd.DataFrame(rows)

# -----------------------------
# 2. REALISTIC POPULARITY SCORE
# -----------------------------
df["popularity_score"] = (
    df["stars"] * 0.6 +
    df["forks"] * 0.25 +
    df["watchers"] * 0.1 -
    df["issues"] * 0.2
)

# convert to classification target
threshold = df["popularity_score"].mean()
df["popularity"] = (df["popularity_score"] > threshold).astype(int)

# -----------------------------
# 3. FEATURES & TARGET
# -----------------------------
X = df[["stars", "forks", "issues", "watchers", "size"]]
y = df["popularity"]

# -----------------------------
# 4. TRAIN TEST SPLIT
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -----------------------------
# 5. FEATURE SCALING (IMPORTANT)
# -----------------------------
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# -----------------------------
# 6. MODEL TRAINING
# -----------------------------
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# -----------------------------
# 7. EVALUATION
# -----------------------------
pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, pred))

# -----------------------------
# 8. FEATURE IMPORTANCE
# -----------------------------
importances = model.feature_importances_
features = ["stars", "forks", "issues", "watchers", "size"]

print("\nFeature Importance:")
for f, imp in zip(features, importances):
    print(f, ":", round(imp, 3))

# -----------------------------
# 9. USER INPUT PREDICTION
# -----------------------------
repo = input("\nEnter GitHub repo (owner/repo): ")

url = f"https://api.github.com/repos/{repo}"
r = requests.get(url)

if r.status_code != 200:
    print("Repo not found ❌")
    exit()

repo_data = r.json()

sample = scaler.transform([[
    repo_data["stargazers_count"],
    repo_data["forks_count"],
    repo_data["open_issues_count"],
    repo_data["watchers_count"],
    repo_data["size"]
]])

result = model.predict(sample)[0]

print("\nResult:")
if result == 1:
    print("POPULAR REPOSITORY ⭐")
else:
    print("LOW POPULARITY ⚠️")