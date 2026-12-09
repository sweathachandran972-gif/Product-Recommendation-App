# Product Recommendation Mini App

A beginner-friendly Flask web app that recommends products by matching a user's search description against product names, categories, and descriptions.

## Features
- Search by product name or description
- TF-IDF text vectorization
- Cosine similarity ranking
- Up to five recommendations with similarity percentages
- Product category, description, image, and price display
- Responsive HTML/CSS interface

## Requirements
- Python 3.9 or newer
- pip

## Setup (Windows PowerShell)

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Project structure

```text
ProductRecommendationApp/
├── app.py
├── products.csv
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## How it works
1. The app loads `products.csv` using pandas.
2. Product name, category, and description are combined into text.
3. `TfidfVectorizer` converts the catalogue text into numerical vectors.
4. User search text is transformed using the same vectorizer.
5. Cosine similarity ranks products and the top five matches are displayed.

The similarity percentage is a text-matching score, not a guarantee of product quality or a customer rating.

## Dataset
The included CSV contains sample products. Replace or extend it with your own catalogue while keeping the same column names: `id,name,category,description,price,image`.
