from flask import Flask, render_template, request, jsonify, session
from flask_sqlalchemy import SQLAlchemy
import json
import os

app = Flask(__name__)
app.secret_key = 'votre_cle_secrete'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ecommerce.db'
db = SQLAlchemy(app)

# Modèle de données
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text)
    image = db.Column(db.String(200))
    category = db.Column(db.String(50))

class Cart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, nullable=False)
    quantity = db.Column(db.Integer, default=1)
    session_id = db.Column(db.String(100))

# Routes principales
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/products')
def products():
    products = Product.query.all()
    return render_template('products.html', products=products)

@app.route('/cart')
def cart():
    cart_items = Cart.query.filter_by(session_id=session.get('session_id')).all()
    cart_products = []
    total = 0
    
    for item in cart_items:
        product = Product.query.get(item.product_id)
        if product:
            cart_products.append({
                'product': product,
                'quantity': item.quantity,
                'subtotal': product.price * item.quantity
            })
            total += product.price * item.quantity
    
    return render_template('cart.html', cart=cart_products, total=total)

# API pour les produits
@app.route('/api/products', methods=['GET', 'POST'])
def api_products():
    if request.method == 'POST':
        data = request.json
        product = Product(
            name=data['name'],
            price=data['price'],
            description=data.get('description', ''),
            image=data.get('image', ''),
            category=data.get('category', '')
        )
        db.session.add(product)
        db.session.commit()
        return jsonify({'message': 'Produit ajouté', 'id': product.id})
    
    products = Product.query.all()
    return jsonify([{
        'id': p.id,
        'name': p.name,
        'price': p.price,
        'description': p.description,
        'image': p.image,
        'category': p.category
    } for p in products])

@app.route('/api/cart/add', methods=['POST'])
def add_to_cart():
    data = request.json
    if 'session_id' not in session:
        import uuid
        session['session_id'] = str(uuid.uuid4())
    
    cart_item = Cart.query.filter_by(
        product_id=data['product_id'],
        session_id=session['session_id']
    ).first()
    
    if cart_item:
        cart_item.quantity += 1
    else:
        cart_item = Cart(
            product_id=data['product_id'],
            quantity=1,
            session_id=session['session_id']
        )
        db.session.add(cart_item)
    
    db.session.commit()
    return jsonify({'message': 'Produit ajouté au panier'})

# Page admin pour générer des produits
@app.route('/admin')
def admin():
    return render_template('admin.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)