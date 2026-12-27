# 💎 Vijayraj Gems & Jewellery

**A complete jewellery shop management system and online store**

Built with Python and Flask, Vijayraj combines in-store operations, customer management, inventory, billing, reports, and a customer-facing e-commerce experience in one elegant application.

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![MySQL](https://img.shields.io/badge/MySQL-8.0+-4479A1?logo=mysql&logoColor=white)](https://www.mysql.com/)
[![License](https://img.shields.io/badge/License-Project%20Use-C9A24B)](#)

</div>

---

## ✨ What This Project Does

| 🛍️ Customer Store | 🧾 Shop Management | 📊 Business Tools |
|---|---|---|
| Browse jewellery | Manage inventory | View sales dashboard |
| Add items to cart | Register customers | Generate reports |
| Secure checkout | Create invoices | Track online orders |
| Track orders | Update stock | Download PDF invoices |

---

## 🖼️ Application Preview

The application uses a premium dark-navy and champagne-gold design inspired by high-end Indian jewellery brands.

- Luxury storefront
- Customer account and order tracking
- Staff dashboard
- Product and category management
- Billing and invoice management
- Revenue and inventory reports

---

## 🧰 Technology

- **Backend:** Python, Flask
- **Database:** MySQL
- **Frontend:** HTML, CSS, JavaScript, Jinja2
- **PDF:** ReportLab
- **Images:** Pillow
- **Configuration:** Python-dotenv

---

## 📁 Project Structure

```text
Disha's Project/
├── backend/          # Flask routes, database, and configuration
├── frontend/
│   ├── css/          # Website and dashboard styles
│   ├── html/         # Store and staff templates
│   ├── images/       # Jewellery and interface images
│   └── js/           # Browser scripts
├── Database/         # Schema and database documentation
├── sql/              # Migration and seed scripts
├── requirements.txt  # Python dependencies
└── run.py            # Application entry point
```

---

## 🚀 Quick Start

### 1. Install Python

Use **Python 3.10 or newer**.

### 2. Create a Virtual Environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux or macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Database

Create a `.env` file in the project root:

```env
FLASK_SECRET_KEY=replace-with-a-long-random-secret
FLASK_DEBUG=False
FLASK_HOST=127.0.0.1
FLASK_PORT=5001

DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your-mysql-password
DB_NAME=vijayraj_jewellery
```

Create the database and apply the SQL setup files:

```bash
mysql -u root -p
```

```sql
CREATE DATABASE vijayraj_jewellery;
USE vijayraj_jewellery;
SOURCE Database/schema.sql;
SOURCE Database/seed.sql;
SOURCE sql/migration_ecommerce.sql;
SOURCE sql/seed_ecommerce.sql;
```

### 5. Run the Application

**Windows**

```bash
python run.py
```

or

```bash
start.bat
```

**Linux or macOS**

```bash
chmod +x start.sh
./start.sh
```

Open **http://127.0.0.1:5001** in your browser.

---

## Public Deployment

GitHub Pages cannot run this application because it requires Python, Flask, and MySQL.
Use a Python web host such as Render and a separately hosted MySQL database.

1. Push this repository to GitHub.
2. In Render, choose **New > Blueprint** and select the repository.
3. Set `SECRET_KEY`, `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, and `DB_NAME`
   in the Render environment settings.
4. Apply `Database/schema.sql`, `Database/seed.sql`, `sql/migration_ecommerce.sql`,
   and `sql/seed_ecommerce.sql` to the hosted MySQL database.
5. Deploy the service and open the public URL shown in the Render dashboard.

The included `render.yaml` starts the app with Gunicorn. The health endpoint is
available at `/health`.

---

## 🔐 Demo Accounts

> Demo accounts may vary depending on the database seed used.

| Account | Typical Username | Access |
|---|---|---|
| Admin | `admin` | Full management access |
| Staff | Username configured in the database | Billing and limited shop operations |
| Customer | Email address registered online | Shopping and order tracking |

Change all demo passwords and secret keys before using the application in production.

---

## 🗄️ Database Scripts

| Script | Purpose |
|---|---|
| `Database/schema.sql` | Core database tables |
| `Database/seed.sql` | Basic application data |
| `sql/migration_ecommerce.sql` | E-commerce schema updates |
| `sql/seed_ecommerce.sql` | Store categories and e-commerce data |
| `sql/rollback_ecommerce.sql` | Revert e-commerce additions |
| `Database/backups/` | Database backup files |

> Do not upload real `.env` files, database files, certificates, private keys, or customer backups to public repositories.

---

## 🔒 Security Notes

- Keep `.env` private.
- Use a strong Flask secret key.
- Replace demo passwords before deployment.
- Use HTTPS and a secure database password in production.
- Regularly back up your database.
- Simulated payment data must not be treated as real payment information.

---

## 🛠️ Useful Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python run.py

# Check repository status
git status

# Push README or code updates
git add .
git commit -m "Update project"
git push
```

---

## 🤝 Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make and test your changes.
4. Submit a pull request.

---

## 📄 Licence

This project is shared for educational and project-use purposes.
