from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import json

app = Flask(__name__)
app.secret_key = 'mysecretkey'

# Load product data
with open('products.json') as f:
    PRODUCTS = json.load(f)

@app.route('/')
def home():
    return render_template('index.html', products=PRODUCTS)

@app.route('/cart')
def cart():
    cart_items = session.get('cart', [])
    return render_template('cart.html', cart=cart_items)

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    product = request.json
    cart = session.get('cart', [])
    cart.append(product)
    session['cart'] = cart
    return jsonify({'message': 'Item added to cart'})

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        # Handle form submission
        name = request.form['name']
        address = request.form['address']
        session.pop('cart', None)  # Clear cart
        return f'Thank you {name}, your order is being processed!'
    return render_template('checkout.html')

if __name__ == '__main__':
    app.run(debug=True)
