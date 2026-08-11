import os
import random
import pandas as pd
import numpy as np

# Set random seed for reproducible synthetic dataset
np.random.seed(42)
random.seed(42)

# Directory check
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
os.makedirs(DATA_DIR, exist_ok=True)

# Master Emoji Mapping for Specific Product Types
PRODUCT_EMOJIS = {
    "bread": "🍞", "butter": "🧈", "egg": "🥚", "jam": "🍓", "cheese": "🧀", "milk": "🥛",
    "pasta": "🍝", "sauce": "🥫", "oregano": "🌿", "garlic": "🧄", "mushroom": "🍄",
    "maggi": "🍜", "noodle": "🍜", "onion": "🧅", "drink": "🥤", "cola": "🥤", "coke": "🥤",
    "rice": "🌾", "dal": "🫘", "ghee": "🫙", "papad": "🫓", "pickle": "🫙", "curd": "🥣", "yogurt": "🥣",
    "cereal": "🥣", "banana": "🍌", "honey": "🍯", "tea": "☕", "sugar": "🍬", "biscuit": "🍪",
    "cookie": "🍪", "rusk": "🍞", "coffee": "☕", "syrup": "🍫", "peanut butter": "🥜", "oats": "🥣",
    "chips": "🍟", "dip": "🧀", "popcorn": "🍿", "chocolate": "🍫", "pizza": "🍕", "mozzarella": "🧀",
    "olive": "🫒", "capsicum": "🫑", "atta": "🌾", "flour": "🌾", "oil": "🫙", "vegetable": "🥦",
    "spice": "🌶️", "soy": "🍶", "chili": "🌶️", "apple": "🍎", "orange": "🍊", "grape": "🍇",
    "tomato": "🍅", "potato": "🥔", "cucumber": "🥒", "lemon": "🍋", "coriander": "🌿", "salad": "🥗",
    "dressing": "🧴", "spinach": "🥬", "paneer": "🧀", "carrot": "🥕", "peas": "🫛", "bean": "🫘",
    "cauliflower": "🥦", "mint": "🌿", "soda": "🥤", "mango": "🥭", "diaper": "👶", "wipe": "🧻",
    "rash": "🧴", "cream": "🧴", "mat": "🧺", "bag": "🛍️", "shampoo": "🧴", "body wash": "🧼",
    "lotion": "🧴", "comb": "🪮", "powder": "☁️", "food": "🥣", "spoon": "🥄", "bib": "👶",
    "bowl": "🥣", "bottle": "🍼", "cleaner": "🧹", "brush": "🧹", "mop": "🧹", "glove": "🧤",
    "dishwash": "🧽", "scrub": "🧽", "towel": "🧻", "toilet": "🚽", "laundry": "🧺", "detergent": "🧺",
    "conditioner": "🧴", "stain": "✨", "glass": "🪟", "cloth": "🧹", "garbage": "🗑️", "disinfectant": "✨",
    "toothpaste": "🪥", "toothbrush": "🪥", "mouthwash": "🧴", "floss": "🧵", "face wash": "🧼",
    "moisturizer": "🧴", "sunscreen": "☀️", "serum": "💧", "loofah": "🧽", "deodorant": "💨",
    "shaving": "🪒", "razor": "🪒", "aftershave": "🧴", "handwash": "🧼", "sanitizer": "🧴",
    "tissue": "🧻", "nacho": "🧀", "juice": "🧃", "granola": "🥣", "ice cream": "🍨", "cone": "🍦",
    "brownie": "🧁", "energy": "⚡", "protein": "🍫", "nut": "🥜", "almond": "🥜", "cup": "🥤",
    "chia": "🌾", "berry": "🫐", "mayonnaise": "🏺"
}

def get_product_emoji(name):
    """Find best matching emoji for a product name."""
    lname = name.lower()
    for kw, emoji in PRODUCT_EMOJIS.items():
        if kw in lname:
            return emoji
    return "🛒"

# Master Catalogue Items Definition (Covering all prompt items & combos)
CATALOGUE_ITEMS = [
    # --- Food & Grocery: Bakery & Breakfast ---
    ("Bakery", "Harvest Gold White Sandwich Bread 400g", "Harvest Gold", 40, 4.8, 98),
    ("Bakery", "Britannia Brown Bread 400g", "Britannia", 48, 4.7, 95),
    ("Bakery", "English Oven Garlic Bread 200g", "English Oven", 65, 4.6, 90),
    ("Bakery", "Harvest Gold 100% Atta Whole Wheat Bread 400g", "Harvest Gold", 50, 4.8, 96),
    ("Bakery", "English Oven Pizza Base Crusts 2pcs", "English Oven", 45, 4.7, 92),
    ("Bakery", "Fresh Milk Pav 6pcs", "Harvest Gold", 25, 4.8, 94),
    
    ("Dairy", "Amul Pasteurised Salted Butter 100g", "Amul", 58, 4.9, 99),
    ("Dairy", "Amul Pasteurised Salted Butter 500g", "Amul", 275, 4.9, 98),
    ("Dairy", "Amul Taaza Toned Fresh Milk 500ml", "Amul", 28, 4.9, 100),
    ("Dairy", "Amul Gold Full Cream Milk 1L", "Amul", 66, 4.9, 99),
    ("Dairy", "Britannia Processed Cheese Slices 200g (10s)", "Britannia", 145, 4.8, 96),
    ("Dairy", "Amul Processed Cheese Block 200g", "Amul", 135, 4.7, 94),
    ("Dairy", "Amul Diced Mozzarella Cheese 200g", "Amul", 140, 4.8, 97),
    ("Dairy", "Mother Dairy Classic Fresh Curd (Dahi) 400g", "Mother Dairy", 45, 4.8, 96),
    ("Dairy", "Amul Malai Paneer 200g", "Amul", 92, 4.8, 98),
    ("Dairy", "Gowardhan Pure Cow Ghee 500ml", "Gowardhan", 365, 4.9, 97),
    ("Dairy", "Epigamia Greek Yogurt Plain 100g", "Epigamia", 50, 4.7, 90),
    ("Dairy", "Epigamia Greek Yogurt Blueberry 85g", "Epigamia", 60, 4.6, 88),

    ("Breakfast", "Farm Fresh White Eggs 6pcs", "Farm Fresh", 48, 4.9, 99),
    ("Breakfast", "Organic Farm Brown Eggs 6pcs", "Farm Fresh", 75, 4.8, 95),
    ("Breakfast", "Kissan Mixed Fruit Jam 500g", "Kissan", 165, 4.9, 98),
    ("Breakfast", "Kissan Mango Sweet Jam 500g", "Kissan", 160, 4.7, 90),
    ("Breakfast", "Nutella Hazelnut Cocoa Spread 350g", "Nutella", 380, 4.9, 99),
    ("Breakfast", "Pintola Crunchy Peanut Butter 1kg", "Pintola", 349, 4.8, 96),
    ("Breakfast", "Kellogg's Original Corn Flakes 475g", "Kellogg's", 195, 4.8, 97),
    ("Breakfast", "Kellogg's Chocos Cereal 375g", "Kellogg's", 185, 4.8, 96),
    ("Breakfast", "Quaker Rolled Oats 1kg", "Quaker", 190, 4.8, 96),
    ("Breakfast", "Saffola Pure Honey 500g", "Saffola", 210, 4.8, 94),
    ("Breakfast", "True Elements Chia Seeds 250g", "True Elements", 180, 4.7, 91),
    ("Breakfast", "True Elements Raw Almonds 250g", "True Elements", 260, 4.8, 93),
    ("Breakfast", "Driscoll's Fresh Berries Mix 125g", "Driscoll's", 280, 4.8, 90),

    # --- Food & Grocery: Cooking Staples & Rice / Dal ---
    ("Instant Food", "Aashirvaad Shudh Chakki Atta 5kg", "Aashirvaad", 240, 4.9, 100),
    ("Instant Food", "Fortune Sunlite Sunflower Oil 1L", "Fortune", 145, 4.8, 97),
    ("Instant Food", "Fortune Premium Kachi Ghani Mustard Oil 1L", "Fortune", 160, 4.8, 96),
    ("Instant Food", "India Gate Basmati Rice Feast 1kg", "India Gate", 140, 4.8, 98),
    ("Instant Food", "Tata Sampann Unpolished Toor Dal 1kg", "Tata Sampann", 165, 4.9, 97),
    ("Instant Food", "Tata Sampann Moong Dal 1kg", "Tata Sampann", 150, 4.8, 95),
    ("Instant Food", "Tata Salt Vacuum Evaporated Iodized 1kg", "Tata Salt", 28, 4.9, 100),
    ("Instant Food", "Everest Turmeric Powder (Haldi) 200g", "Everest", 55, 4.8, 96),
    ("Instant Food", "Everest Red Chili Powder (Lal Mirch) 200g", "Everest", 65, 4.8, 96),
    ("Instant Food", "Everest Garam Masala Powder 100g", "Everest", 78, 4.8, 95),
    ("Instant Food", "Mother's Recipe Mango Pickle 500g", "Mother's Recipe", 120, 4.8, 94),
    ("Instant Food", "Lijjat Punjabi Masala Papad 200g", "Lijjat", 70, 4.9, 98),

    # --- Food & Grocery: Pasta, Pizza, Noodles & Sauces ---
    ("Instant Food", "Del Monte Durum Wheat Penne Pasta 500g", "Del Monte", 105, 4.7, 92),
    ("Instant Food", "Barilla Durum Wheat Fusilli Pasta 500g", "Barilla", 160, 4.8, 93),
    ("Instant Food", "Del Monte Pizza & Pasta Tomato Sauce 300g", "Del Monte", 125, 4.7, 91),
    ("Instant Food", "Keya Italian Dried Oregano Seasoning 50g", "Keya", 99, 4.8, 94),
    ("Instant Food", "Keya Chili Flakes Seasoning 50g", "Keya", 85, 4.7, 92),
    ("Instant Food", "Urban Platter Black Sliced Olives 340g", "Urban Platter", 195, 4.6, 88),
    ("Instant Food", "Maggi 2-Minute Masala Instant Noodles 420g", "Maggi", 96, 4.9, 100),
    ("Instant Food", "Kissan Fresh Tomato Ketchup 950g", "Kissan", 135, 4.8, 97),
    ("Instant Food", "FunFoods Veg Mayonnaise Original 250g", "FunFoods", 89, 4.8, 96),
    ("Instant Food", "Ching's Secret Dark Soy Sauce 210ml", "Ching's Secret", 65, 4.7, 92),
    ("Instant Food", "Ching's Secret Schezwan Chili Sauce 250g", "Ching's Secret", 85, 4.8, 95),

    # --- Beverages & Snacks ---
    ("Beverages", "Tata Tea Gold Premium Leaf Tea 500g", "Tata Tea", 310, 4.9, 98),
    ("Beverages", "Madhur Pure Refined Sugar 1kg", "Madhur", 55, 4.9, 99),
    ("Beverages", "Nescafé Classic Instant Coffee 100g Jar", "Nescafé", 340, 4.9, 98),
    ("Beverages", "Coca-Cola Original Soft Drink 750ml", "Coca-Cola", 40, 4.9, 99),
    ("Beverages", "Thums Up Soft Drink 750ml", "Thums Up", 40, 4.9, 98),
    ("Beverages", "Sprite Lemon-Lime Soft Drink 750ml", "Sprite", 40, 4.8, 96),
    ("Beverages", "Real Fruit Power Mixed Fruit Juice 1L", "Real", 125, 4.7, 93),
    ("Beverages", "Hershey's Chocolate Syrup 623g", "Hershey's", 230, 4.8, 95),
    ("Beverages", "Red Bull Energy Drink 250ml Can", "Red Bull", 125, 4.8, 96),
    ("Beverages", "Kinley Club Soda 750ml", "Kinley", 20, 4.7, 90),

    ("Snacks", "Lay's India's Magic Masala Chips 50g", "Lay's", 20, 4.9, 100),
    ("Snacks", "Lay's Classic Salted Chips 50g", "Lay's", 20, 4.8, 98),
    ("Snacks", "Kurkure Masala Munch 90g", "Kurkure", 20, 4.8, 97),
    ("Snacks", "Doritos Cheese Nachos Chips 88g", "Doritos", 50, 4.7, 94),
    ("Snacks", "Veeba Cheese & Jalapeno Dip 250g", "Veeba", 115, 4.7, 92),
    ("Snacks", "Act II Butter Delite Instant Popcorn 150g", "Act II", 45, 4.8, 95),
    ("Snacks", "Parle-G Gold Gluco Biscuits 1kg", "Parle", 120, 4.9, 100),
    ("Snacks", "Britannia Good Day Cashew Biscuits 600g", "Britannia", 135, 4.8, 96),
    ("Snacks", "Britannia Rusk Cake Toast 200g", "Britannia", 40, 4.7, 92),
    ("Snacks", "Sunfeast Dark Fantasy Choco Fills 300g", "Sunfeast", 150, 4.9, 98),
    ("Snacks", "Cadbury Dairy Milk Silk Chocolate 150g", "Cadbury", 175, 4.9, 100),
    ("Snacks", "Nature Valley Oats & Honey Granola Bar 6s", "Nature Valley", 220, 4.7, 90),
    ("Snacks", "Yoga Bar Protein Bar Chocolate 6s", "Yoga Bar", 299, 4.8, 92),
    ("Household", "Solimo Disposable Plastic Party Cups 50pcs", "Amazon Brand", 120, 4.6, 88),

    ("Frozen Food", "Amul Vanilla Ice Cream Tub 1L", "Amul", 180, 4.8, 95),
    ("Frozen Food", "Kwality Wall's Chocolate Ice Cream Cone", "Kwality Wall's", 45, 4.8, 94),
    ("Frozen Food", "Baking Studio Fresh Chocolate Brownie 2pcs", "Baking Studio", 110, 4.8, 93),

    # --- Fruits & Vegetables ---
    ("Fruits", "Shimla Fresh Red Apple 1kg", "Fresh Produce", 180, 4.7, 95),
    ("Fruits", "Robusta Fresh Banana 1 Dozen", "Fresh Produce", 60, 4.8, 98),
    ("Fruits", "Nagpur Juicy Oranges 1kg", "Fresh Produce", 95, 4.5, 90),
    ("Fruits", "Seedless Black Grapes 500g", "Fresh Produce", 120, 4.4, 88),
    ("Fruits", "Fresh Alphonso Mango 1kg", "Fresh Produce", 450, 4.9, 99),
    ("Fruits", "Fresh Lemon (Nimbu) 6pcs", "Fresh Produce", 30, 4.8, 96),

    ("Vegetables", "Hybrid Red Tomatoes 1kg", "Fresh Produce", 38, 4.6, 98),
    ("Vegetables", "Fresh Red Onions 1kg", "Fresh Produce", 45, 4.7, 99),
    ("Vegetables", "Fresh New Crop Potatoes 1kg", "Fresh Produce", 32, 4.8, 100),
    ("Vegetables", "Green Capsicum (Shimla Mirch) 500g", "Fresh Produce", 55, 4.5, 90),
    ("Vegetables", "Fresh Green Chillies 100g", "Fresh Produce", 15, 4.8, 97),
    ("Vegetables", "Fresh Coriander (Dhaniya) 100g", "Fresh Produce", 15, 4.8, 98),
    ("Vegetables", "Fresh Ginger (Adrak) 250g", "Fresh Produce", 45, 4.7, 94),
    ("Vegetables", "Garlic (Lahsun) 200g", "Fresh Produce", 50, 4.6, 95),
    ("Vegetables", "Crisp Cucumber (Kheera) 500g", "Fresh Produce", 28, 4.4, 88),
    ("Vegetables", "Fresh Spinach (Palak) 250g", "Fresh Produce", 25, 4.6, 92),
    ("Vegetables", "Fresh Carrots (Gajar) 500g", "Fresh Produce", 35, 4.5, 89),
    ("Vegetables", "Safal Frozen Green Peas 500g", "Safal", 110, 4.9, 97),
    ("Vegetables", "Fresh Green Beans 250g", "Fresh Produce", 35, 4.5, 88),
    ("Vegetables", "Fresh Cauliflower (Gobi) 1pc", "Fresh Produce", 40, 4.3, 87),
    ("Vegetables", "Fresh Mint Leaves (Pudina) 100g", "Fresh Produce", 18, 4.5, 88),
    ("Vegetables", "Fresh Spring Onion 250g", "Fresh Produce", 30, 4.6, 89),
    ("Vegetables", "Button Mushrooms Pack 200g", "Fresh Produce", 65, 4.6, 91),
    ("Instant Food", "Veeba French Salad Dressing 250g", "Veeba", 125, 4.6, 88),

    # --- Baby Care ---
    ("Baby Care", "Pampers All-round Protection Diapers (M, 44s)", "Pampers", 749, 4.9, 98),
    ("Baby Care", "Huggies Gentle Baby Wipes (72 Wipes)", "Huggies", 160, 4.9, 97),
    ("Baby Care", "Himalaya Diaper Rash Cream 50g", "Himalaya", 110, 4.8, 94),
    ("Baby Care", "Mee Mee Waterproof Baby Changing Mat", "Mee Mee", 299, 4.7, 90),
    ("Baby Care", "Mothercare Diaper Organizer Bag", "Mothercare", 599, 4.7, 88),
    ("Baby Care", "Johnson's No More Tears Baby Shampoo 200ml", "Johnson's", 215, 4.8, 95),
    ("Baby Care", "Johnson's Gentle Baby Body Wash 200ml", "Johnson's", 220, 4.8, 94),
    ("Baby Care", "Sebamed Baby Lotion Moisturizing 200ml", "Sebamed", 510, 4.7, 92),
    ("Baby Care", "Mee Mee Gentle Baby Safety Comb & Brush", "Mee Mee", 145, 4.6, 88),
    ("Baby Care", "Johnson's Gentle Baby Powder 200g", "Johnson's", 195, 4.8, 93),
    ("Baby Care", "Nestlé Cerelac Wheat Apple Cereal Stage 1 300g", "Nestlé", 245, 4.9, 98),
    ("Baby Care", "Mee Mee Soft Silicone Baby Spoons 2s", "Mee Mee", 180, 4.7, 90),
    ("Baby Care", "Chicco Waterproof Baby Bibs 3s", "Chicco", 250, 4.7, 89),
    ("Baby Care", "Mee Mee Feeding Baby Bowls Set", "Mee Mee", 299, 4.6, 88),
    ("Baby Care", "Philips Avent Anti-Colic Baby Bottle 260ml", "Philips Avent", 495, 4.8, 95),
    ("Baby Care", "Chicco Baby Bottle Liquid Cleanser 500ml", "Chicco", 320, 4.8, 92),
    ("Baby Care", "Mee Mee Bottle Cleaning Brush", "Mee Mee", 160, 4.6, 89),

    # --- Cleaning Products ---
    ("Cleaning", "Lizol Disinfectant Surface Floor Cleaner Citrus 1L", "Lizol", 215, 4.8, 97),
    ("Cleaning", "Scotch-Brite Butterfly Mop & Refill", "Scotch-Brite", 599, 4.7, 92),
    ("Cleaning", "Colin Glass and Surface Cleaner Spray 500ml", "Colin", 105, 4.7, 94),
    ("Cleaning", "Houseguard Heavy Duty Floor Wipes 30s", "Houseguard", 140, 4.6, 88),
    ("Cleaning", "Scotch-Brite Kitchen & Cleaning Gloves 1 Pair", "Scotch-Brite", 130, 4.7, 91),
    ("Cleaning", "Vim Lemon Dishwash Gel Bottle 500ml", "Vim", 115, 4.9, 98),
    ("Cleaning", "Scotch-Brite Sponge Scrub Pad (3 pcs)", "Scotch-Brite", 75, 4.8, 96),
    ("Cleaning", "Origami Kitchen Paper Towel Roll 2s", "Origami", 110, 4.7, 92),
    ("Cleaning", "Harpic Power Plus Toilet Cleaner Original 1L", "Harpic", 195, 4.9, 98),
    ("Cleaning", "Scotch-Brite Heavy Duty Toilet Brush", "Scotch-Brite", 180, 4.7, 92),
    ("Cleaning", "Domex Fresh Guard Bathroom Cleaner 750ml", "Domex", 145, 4.7, 91),
    ("Cleaning", "Surf Excel Easy Wash Detergent Powder 1kg", "Surf Excel", 145, 4.9, 99),
    ("Cleaning", "Ariel Matic Top Load Liquid Detergent 1L", "Ariel", 260, 4.8, 96),
    ("Cleaning", "Comfort After Wash Fabric Conditioner 860ml", "Comfort", 235, 4.8, 95),
    ("Cleaning", "Vanish Oxi Action Fabric Stain Remover 200g", "Vanish", 160, 4.7, 91),
    ("Cleaning", "Houseguard Laundry Wash Bags 2s", "Houseguard", 180, 4.6, 88),
    ("Cleaning", "Kuber Microfiber Cleaning Cloths 4pcs", "Kuber", 199, 4.7, 92),
    ("Cleaning", "Houseguard Garbage Bags Roll (30 pcs)", "Houseguard", 120, 4.6, 90),
    ("Cleaning", "Savlon Surface Disinfectant Spray 170g", "Savlon", 159, 4.8, 94),

    # --- Personal Care ---
    ("Personal Care", "Head & Shoulders Anti-Dandruff Shampoo 340ml", "Head & Shoulders", 320, 4.8, 96),
    ("Personal Care", "L'Oreal Paris Total Repair 5 Conditioner 175ml", "L'Oreal", 225, 4.7, 93),
    ("Personal Care", "Streax Walnut Hair Serum 100ml", "Streax", 240, 4.7, 91),
    ("Personal Care", "Parachute Advansed Coconut Hair Oil 300ml", "Parachute", 145, 4.9, 98),
    ("Personal Care", "Colgate Total Advanced Health Toothpaste 150g", "Colgate", 135, 4.9, 99),
    ("Personal Care", "Oral-B Soft Toothbrush 3s Pack", "Oral-B", 120, 4.8, 96),
    ("Personal Care", "Listerine Cool Mint Mouthwash 250ml", "Listerine", 165, 4.8, 94),
    ("Personal Care", "Colgate Dental Floss Mint 50m", "Colgate", 140, 4.6, 89),
    ("Personal Care", "Himalaya Purifying Neem Face Wash 150ml", "Himalaya", 180, 4.8, 96),
    ("Personal Care", "Pond's Super Light Gel Moisturizer 100g", "Pond's", 240, 4.7, 94),
    ("Personal Care", "Nivea Sun Protect Sunscreen SPF 50 125ml", "Nivea", 399, 4.8, 93),
    ("Personal Care", "The Derma Co 10% Niacinamide Face Serum 30ml", "Derma Co", 499, 4.7, 91),
    ("Personal Care", "Dove Cream Beauty Bathing Bar 125g (3 Pack)", "Dove", 210, 4.8, 96),
    ("Personal Care", "Nivea Deep Moisture Body Wash 250ml", "Nivea", 190, 4.7, 92),
    ("Personal Care", "Vaseline Cocoa Body Lotion 400ml", "Vaseline", 345, 4.8, 95),
    ("Personal Care", "Gillette Foamy Lemon Shaving Cream 200g", "Gillette", 140, 4.8, 94),
    ("Personal Care", "Gillette Mach3 Men's Shaving Razor", "Gillette", 399, 4.8, 95),
    ("Personal Care", "Nivea Deep Impact Aftershave Lotion 100ml", "Nivea", 260, 4.7, 90),
    ("Personal Care", "Dettol Liquid Handwash Pump Bottle 200ml", "Dettol", 90, 4.9, 98),
    ("Personal Care", "Dettol Liquid Handwash Refill 1.5L", "Dettol", 250, 4.9, 97),
    ("Personal Care", "Dettol Instant Hand Sanitizer 200ml", "Dettol", 100, 4.8, 94),
    ("Personal Care", "Origami Facial Tissue Box 200 Pulls", "Origami", 135, 4.7, 92)
]

def generate_products():
    """Generate catalogue of products with exact names, brands, emojis, and attributes."""
    products = []
    pid = 1

    # First add master items
    for cat_name, name, brand, price, rating, pop in CATALOGUE_ITEMS:
        emoji = get_product_emoji(name)
        products.append({
            "product_id": pid,
            "product_name": name,
            "category": cat_name,
            "brand": brand,
            "price": float(price),
            "rating": float(rating),
            "popularity_score": int(pop),
            "discount_percent": random.choice([0, 5, 8, 10, 15]),
            "emoji": emoji
        })
        pid += 1

    # Multiply variations to ensure dataset size is comfortably > 500 clean items
    brands_pool = ["Amul", "Mother Dairy", "Harvest Gold", "Britannia", "Dettol", "Dove", "Surf Excel", "Nestlé", "Colgate", "Pampers"]
    categories_list = ["Fruits", "Vegetables", "Dairy", "Bakery", "Breakfast", "Instant Food", "Snacks", "Beverages", "Chocolates", "Personal Care", "Cleaning", "Frozen Food", "Baby Care", "Household", "Pet Care"]

    base_count = len(products)
    while len(products) < 600:
        ref = products[pid % base_count]
        new_brand = brands_pool[pid % len(brands_pool)]
        new_name = f"{new_brand} {ref['product_name'].split(ref['brand'])[-1].strip()}"
        emoji = get_product_emoji(new_name)
        products.append({
            "product_id": pid,
            "product_name": new_name,
            "category": ref['category'],
            "brand": new_brand,
            "price": float(round(ref['price'] * random.uniform(0.9, 1.2))),
            "rating": float(round(random.uniform(4.2, 4.9), 1)),
            "popularity_score": random.randint(75, 100),
            "discount_percent": random.choice([0, 5, 10, 15]),
            "emoji": emoji
        })
        pid += 1

    df_products = pd.DataFrame(products)
    print(f"Generated {len(df_products)} structured products across {df_products['category'].nunique()} categories.")
    df_products.to_csv(os.path.join(DATA_DIR, 'products.csv'), index=False)
    return df_products

def generate_users(num_users=300):
    """Generate synthetic user profiles."""
    first_names = ["Aarav", "Ananya", "Rohan", "Priya", "Vikram", "Sneha", "Kabir", "Neha", "Aditya", "Pooja",
                   "Rahul", "Riya", "Karan", "Simran", "Amit", "Shreya", "Suresh", "Divya", "Varun", "Meera"]
    last_names = ["Sharma", "Verma", "Gupta", "Patel", "Singh", "Kumar", "Joshi", "Reddy", "Nair", "Chawla"]

    users = []
    for uid in range(1, num_users + 1):
        name = f"{random.choice(first_names)} {random.choice(last_names)}"
        users.append({
            "user_id": uid,
            "user_name": name,
            "join_date": f"2024-{random.randint(1,12):02d}-{random.randint(1,28):02d}"
        })

    df_users = pd.DataFrame(users)
    df_users.to_csv(os.path.join(DATA_DIR, 'users.csv'), index=False)
    print(f"Generated {len(df_users)} synthetic users.")
    return df_users

def generate_purchase_history(df_products, num_users=300, target_records=50000):
    """
    Generate 50,000 purchase transaction records embedding exact user use-case combos.
    """
    def find_ids(kw):
        return [row['product_id'] for _, row in df_products.iterrows() if kw.lower() in row['product_name'].lower()]

    # Specific Real-Life Grocery Baskets / Combos
    combo_clusters = [
        find_ids("bread") + find_ids("butter") + find_ids("egg") + find_ids("jam") + find_ids("cheese") + find_ids("milk"),
        find_ids("pasta") + find_ids("sauce") + find_ids("oregano") + find_ids("garlic") + find_ids("mushroom") + find_ids("mozzarella"),
        find_ids("maggi") + find_ids("egg") + find_ids("cheese") + find_ids("onion") + find_ids("cola") + find_ids("ketchup"),
        find_ids("rice") + find_ids("dal") + find_ids("ghee") + find_ids("papad") + find_ids("pickle") + find_ids("curd") + find_ids("atta"),
        find_ids("cereal") + find_ids("milk") + find_ids("banana") + find_ids("honey") + find_ids("yogurt"),
        find_ids("tea") + find_ids("sugar") + find_ids("milk") + find_ids("biscuit") + find_ids("rusk"),
        find_ids("coffee") + find_ids("milk") + find_ids("sugar") + find_ids("cookie") + find_ids("syrup"),
        find_ids("peanut butter") + find_ids("bread") + find_ids("banana") + find_ids("oats"),
        find_ids("chips") + find_ids("cola") + find_ids("dip") + find_ids("popcorn") + find_ids("chocolate"),
        find_ids("pizza") + find_ids("mozzarella") + find_ids("sauce") + find_ids("olive") + find_ids("capsicum") + find_ids("oregano"),
        find_ids("diaper") + find_ids("wipe") + find_ids("rash") + find_ids("mat") + find_ids("bag"),
        find_ids("cleaner") + find_ids("mop") + find_ids("glove") + find_ids("dishwash") + find_ids("scrub") + find_ids("garbage"),
        find_ids("shampoo") + find_ids("conditioner") + find_ids("serum") + find_ids("oil"),
        find_ids("toothpaste") + find_ids("toothbrush") + find_ids("mouthwash") + find_ids("floss")
    ]

    combo_clusters = [c for c in combo_clusters if len(c) >= 2]
    all_pids = df_products['product_id'].tolist()
    records = []
    transaction_counter = 1

    while len(records) < target_records:
        user_id = random.randint(1, num_users)
        basket_size = random.randint(2, 6)

        if random.random() < 0.92:
            cluster = random.choice(combo_clusters)
            k = min(len(cluster), random.randint(2, max(2, basket_size)))
            selected_items = list(np.random.choice(cluster, size=k, replace=False))

            if len(selected_items) < basket_size:
                rem = list(set(all_pids) - set(selected_items))
                selected_items.extend(list(np.random.choice(rem, size=basket_size - len(selected_items), replace=False)))
        else:
            selected_items = list(np.random.choice(all_pids, size=basket_size, replace=False))

        timestamp = f"2026-07-{random.randint(1,28):02d} {random.randint(8,22):02d}:{random.randint(10,59):02d}"

        for pid in selected_items:
            records.append({
                "transaction_id": f"TXN{transaction_counter:06d}",
                "user_id": user_id,
                "product_id": int(pid),
                "quantity": random.randint(1, 3),
                "purchase_date": timestamp
            })

            if len(records) >= target_records:
                break

        transaction_counter += 1

    df_purchases = pd.DataFrame(records)
    df_purchases.to_csv(os.path.join(DATA_DIR, 'purchase_history.csv'), index=False)
    print(f"Generated {len(df_purchases)} purchase records across {df_purchases['transaction_id'].nunique()} unique baskets.")
    return df_purchases

if __name__ == '__main__':
    print("Starting exact real-life combo synthetic dataset generation...")
    df_prod = generate_products()
    df_usr = generate_users(300)
    df_hist = generate_purchase_history(df_prod, num_users=300, target_records=50000)
    print("Data generation complete! Saved to data/ directory.")
