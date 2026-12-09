# 🛍️ AI-Powered Product Recommendation System

An intelligent product recommendation web application built using **Python, Flask, Pandas, and Machine Learning techniques**. It helps users discover relevant products based on their search descriptions.

## 🚀 Features

- 🔍 Search products by name or description.
- 🤖 AI-powered text matching using TF-IDF.
- 📊 Product ranking using Cosine Similarity.
- 🎯 Displays up to 5 relevant product recommendations.
- 💰 Shows product prices and categories.
- 📱 Responsive and user-friendly interface.
- 📈 Displays similarity match percentages.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| Pandas | Dataset management |
| Scikit-learn | Machine learning |
| HTML5 | Web structure |
| CSS3 | Website styling |
| CSV | Product dataset |

## 🧠 How It Works

1. The application loads product information from `products.csv`.
2. Product names, categories, and descriptions are combined.
3. TF-IDF converts product text into numerical vectors.
4. User search input is converted into a vector.
5. Cosine Similarity calculates text similarity.
6. The application displays the top matching products.

## 📂 Project Structure

```text
ProductRecommendationApp/
│
├── app.py
├── products.csv
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Product-Recommendation-App.git
```

### 2. Open the project folder

```bash
cd Product-Recommendation-App
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000
```

## 📊 Dataset

The application uses a CSV dataset containing:

- Product ID
- Product Name
- Category
- Description
- Price
- Image

You can add more products to improve the recommendation results.

## 🔮 Future Enhancements

- Advanced machine learning recommendation models.
- Personalized product recommendations.
- User login and registration.
- Product filtering and sorting.
- Database integration.
- Cloud deployment.
