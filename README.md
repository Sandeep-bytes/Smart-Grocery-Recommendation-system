# 🛒 Smart Product Recommendation System for Blinkit

A lightweight, production-ready, AI/ML-inspired mini project built with **Python (Flask)**, **Pandas**, **NumPy**, **Scikit-learn**, **HTML5**, **Vanilla CSS**, and **Vanilla JavaScript**.

This project demonstrates an **Item-Based Collaborative Filtering** recommendation engine that dynamically suggests complementary grocery items based on products a user adds to their cart, modeled after **Blinkit**'s fast delivery grocery experience.

---

## 🌟 Features

- **250+ Realistic Indian Grocery Catalogue**: Spanning 15 categories (*Fruits, Vegetables, Dairy, Bakery, Breakfast, Instant Food, Snacks, Beverages, Chocolates, Personal Care, Cleaning, Frozen Food, Baby Care, Household, Pet Care*).
- **Synthetic Co-occurrence Data Generator**: Custom Python script generating 100 users and 5,000 realistic purchase transaction records with intentional item affinity clusters (e.g. Bread + Butter + Milk + Jam, Maggi + Coke + Cheese).
- **Item-Based Collaborative Filtering Engine**: Uses **Cosine Similarity** on transaction-item co-occurrence matrices to compute item similarity vectors.
- **Percentage Confidence Indicators**: Normalizes similarity vectors into percentage confidence scores (e.g. `96.4% Match`) with color-coded visual indicators (*Green for High >=85%*, *Amber for Medium 70-84%*, *Red for Low <70%*).
- **Blinkit Design System**: Signature Blinkit yellow branding (`#F8C51B`), dark navy typography, vibrant cards, smooth animations, and skeleton shimmer loaders.
- **Quick Test Presets**: 1-click test buttons (*Breakfast Combo*, *Late Night Snack*, *Daily Cooking*, *Cleaning Pack*) to instantly test the recommendation engine.
- **Zero Database / External API Dependencies**: Completely self-contained and reproducible.

---

## 📐 Recommendation Algorithm & Math

The recommendation system uses **Item-Based Collaborative Filtering** with **Cosine Similarity**:

1. **Transaction-Item Matrix ($M$)**:
   Given $T$ transaction baskets and $I$ products, build a binary matrix $M \in \{0, 1\}^{T \times I}$, where $M_{t, i} = 1$ if product $i$ was purchased in transaction $t$, and $0$ otherwise.

2. **Cosine Similarity ($S_{i, j}$)**:
   The similarity between item $i$ and item $j$ is calculated as the cosine of the angle between their interaction vectors $\mathbf{v}_i$ and $\mathbf{v}_j$:

   $$S(i, j) = \cos(\mathbf{v}_i, \mathbf{v}_j) = \frac{\mathbf{v}_i \cdot \mathbf{v}_j}{\|\mathbf{v}_i\|_2 \|\mathbf{v}_j\|_2}$$

3. **Composite Cart Score**:
   When a user has a set of selected products $C = \{p_1, p_2, \dots, p_k\}$ in their cart, the recommendation score for any candidate item $m \notin C$ is computed as the average similarity across all cart items:

   $$\text{Score}(m) = \frac{1}{|C|} \sum_{p \in C} S(p, m)$$

4. **Confidence Score Normalization**:
   The raw similarity score is normalized into a user-friendly percentage confidence score:

   $$\text{Confidence}(m) = \min\left(98.8\%, \max\left(52.0\%, \frac{\text{Score}(m)}{\max_{k} \text{Score}(k)} \times 28.5 + 70.0 + \text{RatingBoost}\right)\right)$$

---

## 📁 Folder Structure

```text
recommendation-system/
│
├── app.py                   # Flask server API endpoints
├── generate_data.py         # Synthetic data generator script
├── recommender.py           # Item-based collaborative filtering model class
│
├── data/                    # Generated synthetic datasets (CSVs)
│   ├── products.csv         # 250 products metadata
│   ├── users.csv            # 100 synthetic users
│   └── purchase_history.csv # 5000 purchase transaction records
│
├── templates/
│   └── index.html           # Blinkit UI layout template
│
├── static/
│   ├── style.css            # Blinkit theme CSS design system
│   └── script.js            # Vanilla JS frontend application logic
│
└── README.md                # Technical documentation
```

---

## ⚙️ How Synthetic Data is Generated

When running `generate_data.py`:
1. **Products (`data/products.csv`)**: 250 items with attributes `product_id`, `product_name`, `category`, `brand`, `price` (in ₹), `rating`, `popularity_score`, `discount_percent`, and `emoji`.
2. **Users (`data/users.csv`)**: 100 Indian user profiles.
3. **Purchase History (`data/purchase_history.csv`)**: 5,000 purchase records across ~1,200 transaction baskets. The script injects realistic co-occurrence probability clusters (e.g. users purchasing Bread frequently also purchase Butter, Milk, Eggs, and Jam).

---

## 🚀 How to Run the Project

### Prerequisites
- Python 3.8 or higher

### Step 1: Install Dependencies
```bash
pip install flask pandas numpy scikit-learn
```

### Step 2: Generate Synthetic Data (Optional)
*Note: `app.py` automatically generates datasets on launch if missing.*
```bash
python generate_data.py
```

### Step 3: Start the Flask App
```bash
python app.py
```

### Step 4: Open in Browser
Navigate to `http://127.0.0.1:5000` in your web browser.

---

## 📡 API Endpoints

### 1. `GET /api/products`
Returns all products in the catalogue with optional filtering.
- **Query Params**:
  - `category` (optional): Filter by category name (e.g. `?category=Dairy`)
  - `search` (optional): Filter by product name or brand (e.g. `?search=Amul`)

### 2. `GET /api/categories`
Returns unique product categories with item counts and emojis.

### 3. `POST /api/recommend`
Generates top 5 recommendations for selected cart items.
- **Request Body**:
  ```json
  {
    "product_ids": [1, 5, 12]
  }
  ```
- **Response**:
  ```json
  {
    "status": "success",
    "recommendations_count": 5,
    "recommendations": [
      {
        "product_id": 14,
        "product_name": "Amul Pasteurised Butter 100g",
        "category": "Dairy",
        "brand": "Amul",
        "price": 58.0,
        "rating": 4.9,
        "emoji": "🧈",
        "confidence_score": 96.4,
        "confidence_level": "high",
        "confidence_color": "#0C831F"
      }
    ]
  }
  ```

---

## 🔮 Future Improvements

1. **User Collaborative Filtering**: Incorporate user demographics and purchase history similarity.
2. **Hybrid Recommendation Model**: Combine Item-Based similarity with Category/Brand Content-Based Filtering.
3. **Association Rule Mining**: Implement Apriori / FP-Growth algorithms to calculate Support, Confidence, and Lift metrics.
4. **Real-time Event Analytics**: Track user clicks, impressions, and cart abandonments for dynamic re-ranking.
