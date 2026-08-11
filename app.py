import os
import sys
from flask import Flask, render_template, request, jsonify

# Ensure local modules can be imported
sys.path.insert(0, os.path.dirname(__file__))

from recommender import BlinkitRecommender
import generate_data

app = Flask(__name__)

# Auto-bootstrap synthetic datasets if not present
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
PRODUCTS_CSV = os.path.join(DATA_DIR, 'products.csv')

def ensure_dataset_exists():
    """Verify CSV dataset files exist; generate them if missing."""
    if not os.path.exists(PRODUCTS_CSV):
        print("Dataset not found. Generating synthetic grocery catalogue and purchase history...")
        df_prod = generate_data.generate_products()
        df_usr = generate_data.generate_users(100)
        df_hist = generate_data.generate_purchase_history(df_prod, num_users=100, target_records=5000)
        print("Data auto-generation complete.")

# Initialize dataset and recommender model on startup
ensure_dataset_exists()
recommender = BlinkitRecommender(data_dir=DATA_DIR)

@app.route('/')
def index():
    """Render main homepage for Blinkit Recommendation System."""
    return render_template('index.html')

@app.route('/api/products', methods=['GET'])
def get_products():
    """
    Returns catalogue of products.
    Optional query parameters:
    - category: Filter by category (e.g. ?category=Dairy)
    - search: Filter by product name or brand (e.g. ?search=Amul)
    """
    category_filter = request.args.get('category', '').strip()
    search_query = request.args.get('search', '').strip().lower()

    df = recommender.products_df.copy()

    if category_filter and category_filter != 'All':
        df = df[df['category'] == category_filter]

    if search_query:
        df = df[
            df['product_name'].str.lower().str.contains(search_query) |
            df['brand'].str.lower().str.contains(search_query) |
            df['category'].str.lower().str.contains(search_query)
        ]

    products = df.to_dict(orient='records')
    return jsonify({
        "status": "success",
        "total": len(products),
        "products": products
    })

@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Returns unique list of product categories with counts and emojis."""
    cat_counts = recommender.products_df['category'].value_counts().to_dict()
    categories = []
    
    # All option
    categories.append({
        "name": "All",
        "emoji": "🛒",
        "count": len(recommender.products_df)
    })
    
    for cat_name, count in cat_counts.items():
        emoji = generate_data.CATEGORY_EMOJIS.get(cat_name, "🛍️")
        categories.append({
            "name": cat_name,
            "emoji": emoji,
            "count": count
        })

    return jsonify({
        "status": "success",
        "categories": categories
    })

@app.route('/recommend', methods=['POST'])
@app.route('/api/recommend', methods=['POST'])
def recommend():
    """
    Generates top product recommendations given selected product IDs.
    Payload: { "product_ids": [1, 5, 12] }
    """
    try:
        data = request.get_json(force=True) or {}
        selected_ids = data.get('product_ids', [])
        
        # Handle single ID or list
        if not isinstance(selected_ids, list):
            selected_ids = [selected_ids]

        recommendations = recommender.get_recommendations(selected_ids, top_n=5)

        return jsonify({
            "status": "success",
            "selected_product_ids": selected_ids,
            "recommendations_count": len(recommendations),
            "recommendations": recommendations
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 400

if __name__ == '__main__':
    print("Starting Blinkit Recommendation Engine Flask Server on http://127.0.0.1:5000")
    app.run(host='0.0.0.0', port=5000, debug=False)
