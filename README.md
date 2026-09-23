# 🍽️ Restaurant & Food Delivery REST API (FastAPI)

![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00?style=for-the-badge&logo=python&logoColor=white)
![Database](https://img.shields.io/badge/SQLite-PostgreSQL-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

A high-speed backend REST API for restaurant menu management, food order processing, and delivery status tracking built with **FastAPI** and **SQLAlchemy (2.0 Mapped Syntax)**.

---

## 📋 Features

- **🍕 Category & Menu Management**: Full CRUD operations for menu categories and food items with dynamic pricing.
- **🛒 Order Processing**: Multi-item order creation with automatic total calculation (`Order` & `OrderItem` models).
- **📱 Delivery Information**: Customer address and phone number tracking with order status flags.
- **🛡 Pydantic Validation**: Input validation and response serialization.
- **⚡ Async Database Queries**: Modern SQLAlchemy 2.0 type-annotated mappings and relationship management.

---

## 🏗 Database Schema & Data Models

- **Category**: `id`, `name`, `menu_items` (relationship)
- **MenuItem**: `id`, `name`, `price`, `description`, `category_id`
- **Order**: `id`, `address`, `phone_number`, `total`, `status`
- **OrderItem**: `id`, `order_id`, `menu_item_id`, `quantity`, `total`

---

## ⚙️ How to Run

1. **Clone the repo:**
   ```bash
   git clone https://github.com/Juravoyev/restaurant_fastapi.git
   cd restaurant_fastapi
   ```

2. **Create virtual environment & install requirements:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Run the API server:**
   ```bash
   uvicorn main:app --reload
   ```

4. **Explore OpenAPI docs:**
   Open `http://127.0.0.1:8000/docs` in your browser.

---

## 👨‍💻 Author

**Shams Juravoyev**  
- Telegram: [@Juravoyev](https://t.me/Juravoyev)  
- LinkedIn: [Shams Juravoyev](https://www.linkedin.com/in/shams-juravoyev-3017473ab/)  
- GitHub: [@Juravoyev](https://github.com/Juravoyev)  
