// Fonction pour ajouter au panier
function addToCart(productId) {
    fetch('/api/cart/add', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ product_id: productId })
    })
    .then(response => response.json())
    .then(data => {
        alert('Produit ajouté au panier !');
    })
    .catch(error => {
        console.error('Erreur:', error);
        alert('Erreur lors de l\'ajout au panier');
    });
}

// Fonction pour générer des produits (admin)
function generateProduct() {
    const productData = {
        name: document.getElementById('name').value,
        price: parseFloat(document.getElementById('price').value),
        description: document.getElementById('description').value,
        image: document.getElementById('image').value,
        category: document.getElementById('category').value
    };

    fetch('/api/products', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(productData)
    })
    .then(response => response.json())
    .then(data => {
        alert('Produit créé avec succès ! ID: ' + data.id);
        // Réinitialiser le formulaire
        document.querySelector('.admin-form').reset();
    })
    .catch(error => {
        console.error('Erreur:', error);
        alert('Erreur lors de la création du produit');
    });
}