# HomeCartWithCWH

A Django-based e-commerce learning project with product browsing, search, order management, order tracking, blog pages, and a checkout flow.

## Features in the current codebase

- **Product catalogue:** Displays products grouped by category.
- **Search:** Searches product names, descriptions, and categories.
- **Product details:** Provides an individual product view.
- **Contact form:** Stores contact submissions.
- **Orders:** Creates order records and an initial order update during checkout.
- **Order tracking:** Looks up an order using its ID and email address and returns its update history.
- **Blog:** Includes a separate Django blog application.
- **Payment callback flow:** Contains a Paytm integration configured for a staging/local-development setup. This is not production-ready.

## Tech Stack

- **Backend:** Python, Django 3.2
- **Frontend:** Django templates, HTML, CSS, Bootstrap
- **Database configuration:** PostgreSQL (configured through environment variables)
- **Other packages:** psycopg2-binary, python-dotenv, Pillow, cryptography

## Project Structure

```text
.
├── blog/          # Blog application
├── mac/           # Django project settings and URL configuration
├── payTm/         # Payment checksum helper
├── shop/          # Products, contact, orders, checkout, and tracking
├── static/        # Static assets
├── manage.py
└── requirements.txt
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/CodeBLooded-01/E-commerce-website.git
cd E-commerce-website
```

### 2. Create and activate a virtual environment

**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the database and Django settings

The current settings load values from a local `.env` file. Configure the following variables for your PostgreSQL instance:

```env
SECRET_KEY=replace_with_a_local_secret
PG_NAME=your_database_name
PG_USER=your_database_user
PG_PASSWORD=your_database_password
PG_HOST=localhost
PG_PORT=5432
```

Create the database before running migrations.

### 5. Apply migrations and start the server

```bash
python manage.py migrate
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

## Screenshots

### Shopping Page

![Shopping Page](main_page.png)

## Development Notes

- The repository includes a local SQLite database file, but the active Django settings are configured for PostgreSQL.
- The payment flow currently uses staging/local-development configuration. Use sandbox credentials only while testing.
- Before any deployment, move all payment credentials into environment variables, rotate any credentials that have been exposed, set `DEBUG=False`, configure a restricted `ALLOWED_HOSTS`, and review Django's deployment security checklist.
- Automated test coverage is currently minimal; add tests for checkout, order tracking, product search, and payment callbacks before relying on the application.

---

This project is intended for learning and demonstration. It should not be used to process real customer payments in its current configuration.
