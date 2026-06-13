import requests
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# -----------------------------
# 1. FETCH DATA (GITHUB API)
# -----------------------------
url = "https://api.github.com/search/repositories?q=machine+learning&sort=stars&order=desc"
data = requests.get(url).json()["items"]

rows = []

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
# 2. CREATE LABEL (POPULARITY)
# -----------------------------
df["popularity_score"] = (
    df["stars"] * 0.5 +
    df["forks"] * 0.3 +
    df["watchers"] * 0.2 -
    df["issues"] * 0.2
)

df["popularity"] = (df["popularity_score"] > df["popularity_score"].median()).astype(int)

# -----------------------------
# 3. TRAIN MODEL
# -----------------------------
X = df[["stars", "forks", "issues", "watchers", "size"]]
y = df["popularity"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier()
model.fit(X_train, y_train)

# -----------------------------
# 4. ACCURACY CHECK
# -----------------------------
pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, pred))

# -----------------------------
# 5. USER INPUT PREDICTION
# -----------------------------
repo = input("\nEnter GitHub repo (owner/repo): ")

url = f"https://api.github.com/repos/{repo}"
r = requests.get(url)

if r.status_code != 200:
    print("Repo not found ❌")
    exit()

repo_data = r.json()

sample = pd.DataFrame([[
    repo_data["stargazers_count"],
    repo_data["forks_count"],
    repo_data["open_issues_count"],
    repo_data["watchers_count"],
    repo_data["size"]
]], columns=["stars", "forks", "issues", "watchers", "size"])

result = model.predict(sample)[0]

if result == 1:
    print("Result: POPULAR REPOSITORY ⭐")
else:
    print("Result: LOW POPULARITY ⚠️")