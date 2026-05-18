import pandas as pd
from sklearn.linear_model import LogisticRegression
import pickle

# Simple dataset
data = {
    "hours": [1, 2, 3, 4, 5, 6],
    "attendance": [50, 55, 60, 65, 70, 80],
    "result": [0, 0, 0, 1, 1, 1]  # 0 = Fail, 1 = Pass
}

df = pd.DataFrame(data)

X = df[["hours", "attendance"]]
y = df["result"]

model = LogisticRegression()
model.fit(X, y)

pickle.dump(model, open("model.pkl", "wb"))

print("Model trained!")