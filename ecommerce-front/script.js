// Sample product stock
const products = [
    { id: 1, name: "T-Shirt", price: 19.99, image: "https://via.placeholder.com/220x150?text=T-Shirt" },
    { id: 2, name: "Sneakers", price: 49.99, image: "https://via.placeholder.com/220x150?text=Sneakers" },
    { id: 3, name: "Backpack", price: 34.99, image: "https://via.placeholder.com/220x150?text=Backpack" },
    { id: 4, name: "Hoodie", price: 29.99, image: "https://via.placeholder.com/220x150?text=Hoodie" },
    { id: 5, name: "Watch", price: 59.99, image: "https://via.placeholder.com/220x150?text=Watch" }
  ];
  
  // Display products
  function loadProducts(items) {
    const grid = document.getElementById("productGrid");
    grid.innerHTML = "";
    items.forEach(product => {
      const card = document.createElement("div");
      card.className = "product-card";
      card.innerHTML = `
        <img src="${product.image}" alt="${product.name}">
        <h3>${product.name}</h3>
        <p>$${product.price.toFixed(2)}</p>
        <button>Add to Cart</button>
      `;
      grid.appendChild(card);
    });
  }
  
  // Search functionality
  document.getElementById("search").addEventListener("input", function() {
    const query = this.value.toLowerCase();
    const filtered = products.filter(p => p.name.toLowerCase().includes(query));
    loadProducts(filtered);
  });
  
  loadProducts(products);
  