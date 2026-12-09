from flask import Flask, render_template, request
import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "products.csv"

products = pd.read_csv(DATA_FILE)
products["description"] = products["description"].fillna("").astype(str)
products["category"] = products["category"].fillna("").astype(str)

# Combine name, category and description for better recommendations.
products["combined_text"] = (
    products["name"].fillna("").astype(str) + " " +
    products["category"] + " " +
    products["description"]
)

vectorizer = TfidfVectorizer(stop_words="english")
product_vectors = vectorizer.fit_transform(products["combined_text"])


def recommend_products(search_text, limit=5):
    query_vector = vectorizer.transform([search_text])
    scores = cosine_similarity(query_vector, product_vectors).flatten()

    # Do not recommend products when none of the query terms match.
    ranked_indices = scores.argsort()[::-1]
    results = []

    for index in ranked_indices:
        score = float(scores[index])
        if score <= 0:
            continue

        item = products.iloc[index].drop(labels=["combined_text"]).to_dict()
        item["similarity"] = round(score * 100, 1)
        results.append(item)

        if len(results) >= limit:
            break

    return results


@app.route("/", methods=["GET", "POST"])
def home():
    search_text = ""
    recommendations = []
    searched = False

    if request.method == "POST":
        searched = True
        search_text = request.form.get("search", "").strip()
        if search_text:
            recommendations = recommend_products(search_text)

    return render_template(
        "index.html",
        search_text=search_text,
        recommendations=recommendations,
        searched=searched
    )


if __name__ == "__main__":
    app.run(debug=True)
