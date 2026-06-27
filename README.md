# 🛒 ShopKart — Django E-Commerce Platform

A full-featured e-commerce web application built with **Django**, inspired by Amazon's core shopping experience. Built as a learning/portfolio project demonstrating full-stack web development with Python.

> ⚠️ This is an educational project, not affiliated with Amazon in any way.

## ✨ Features

- 🔐 **User Authentication** — Sign up, log in, log out (Django's built-in auth system)
- 📦 **Dynamic Product Catalog** — Products and categories stored in the database, not hardcoded
- 🔍 **Search & Category Filters** — Find products by keyword or browse by category
- 🛍️ **Shopping Cart** — Add, increase/decrease quantity, remove items (persists per user)
- 💳 **Checkout & Payments** — Real checkout flow integrated with **Stripe** (test mode)
- 📜 **Order History** — Users can view past orders and order status
- 🛠️ **Admin Panel** — Manage products, categories, and orders via Django Admin (no extra code needed)
- 📱 **Responsive UI** — Built with Bootstrap 5

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django 5 (Python) |
| Database | SQLite (dev) / PostgreSQL (production-ready) |
| Frontend | Django Templates + Bootstrap 5 |
| Payments | Stripe Checkout (test mode) |
| Deployment | Render / Railway compatible |

## 📂 Project Structure

```
amazon_clone/
├── ecommerce/          # Project settings, URLs
├── store/               # Products, cart, orders, checkout
│   ├── models.py         # Category, Product, Cart, Order, OrderItem
│   ├── views.py          # All shopping logic
│   ├── admin.py          # Admin panel config
│   └── templates/store/  # Product pages, cart, checkout
├── accounts/            # Signup, login, logout
├── templates/           # Shared base template (navbar, footer)
├── requirements.txt
└── manage.py
```

## 🚀 Getting Started (Local Setup)

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/shopkart.git
cd shopkart
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
cp .env.example .env
# Edit .env and add your Stripe TEST keys from https://dashboard.stripe.com/test/apikeys
```

### 5. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create an admin account
```bash
python manage.py createsuperuser
```

### 7. Run the development server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` for the storefront and `http://127.0.0.1:8000/admin/` to add products/categories.

## 🧪 Testing Payments

This project uses **Stripe test mode** — no real money is ever charged. Use this test card at checkout:

- Card number: `4242 4242 4242 4242`
- Expiry: any future date
- CVC: any 3 digits

## 🗺️ Roadmap / Ideas for Extension

- [ ] Product reviews & ratings
- [ ] Wishlist feature
- [ ] Email order confirmations
- [ ] Product image gallery (multiple images per product)
- [ ] REST API with Django REST Framework + React frontend (v2)

## 📄 License

This project is open-source and available for learning purposes.

---

Built as a personal/college project to learn full-stack Django development.
