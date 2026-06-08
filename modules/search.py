import pandas as pd
import os

def load_data():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "..", "data", "incidents.csv")
    return pd.read_csv(csv_path)


def keyword_search(query):
    df = load_data()
    words = query.lower().split()

    def score(row):
        text = (row["title"] + " " + row["description"]).lower()
        return sum(1 for w in words if w in text)

    df["score"] = df.apply(score, axis=1)

    return df[df["score"] > 0].sort_values("score", ascending=False)