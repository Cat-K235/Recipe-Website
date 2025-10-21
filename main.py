from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Local recipe database (could be loaded from JSON later)
RECIPES = [
    {
        "name": "Spaghetti Bolognese",
        "ingredients": ["spaghetti", "tomato", "beef", "onion", "garlic"],
        "time": "30 minutes",
        "desc": "Classic Italian pasta dish with rich meat sauce."
    },
    {
        "name": "Chicken Fried Rice",
        "ingredients": ["chicken", "rice", "egg", "soy sauce", "carrot"],
        "time": "25 minutes",
        "desc": "Quick and tasty stir-fried rice with chicken and veggies."
    },
    {
        "name": "Vegetable Stir Fry",
        "ingredients": ["broccoli", "carrot", "bell pepper", "soy sauce", "ginger"],
        "time": "15 minutes",
        "desc": "Healthy mix of colorful vegetables sautéed in soy sauce."
    },
    {
        "name": "Pancakes",
        "ingredients": ["flour", "egg", "milk", "sugar", "butter"],
        "time": "20 minutes",
        "desc": "Fluffy golden pancakes perfect for breakfast."
    },
    {
        "name": "Omelette",
        "ingredients": ["egg", "milk", "cheese", "onion", "tomato"],
        "time": "10 minutes",
        "desc": "Simple, protein-packed breakfast favorite."
    },
    {
        "name": "Garlic Butter Shrimp",
        "ingredients": ["shrimp", "garlic", "butter", "lemon", "parsley"],
        "time": "15 minutes",
        "desc": "Juicy shrimp sautéed in garlic butter sauce."
    },
    {
        "name": "Beef Tacos",
        "ingredients": ["beef", "tortilla", "cheese", "tomato", "lettuce"],
        "time": "20 minutes",
        "desc": "Mexican-style tacos with seasoned beef and toppings."
    },
    {
        "name": "Tomato Soup",
        "ingredients": ["tomato", "onion", "cream", "garlic", "basil"],
        "time": "25 minutes",
        "desc": "Smooth and comforting soup made with fresh tomatoes."
    },
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search')
def search():
    query = request.args.get('q', '').lower()
    if not query:
        return jsonify([])

    results = [
        r for r in RECIPES
        if any(query in ingredient for ingredient in r['ingredients'])
    ]
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)
