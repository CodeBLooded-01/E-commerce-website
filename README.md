# HomeCartWithCWH

A Django-based e-commerce learning project with product browsing, search, order management, order tracking, blog pages, and a Paytm staging checkout integration.

## Features in the current codebase

- Product catalogue grouped by category.
- Product search and detail pages.
- Contact form submissions.
- Order creation and order tracking.
- Blog pages through a separate Django application.
- Paytm checksum generation and callback verification (sandbox configuration only).

## Technology

- **Backend:** Python, Django 3.2
- **Frontend:** Django templates, HTML, CSS, Bootstrap
- **Database:** PostgreSQL
- **Other packages:** psycopg2-binary, python-dotenv, Pillow, cryptography

## Project Structure

```text
.
├── blog/          # Blog application
├── mac/           # Django settings and URL configuration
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

```powershell
python -m venv .venv
.venv\\Scripts\\activate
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

### 4. Configure environment variables

Copy the example file:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Set your local PostgreSQL database values and a new Django secret. The Paytm variables are only required when testing the payment flow.

| Variable | Purpose |
| --- | --- |
| `SECRET_KEY` | Django signing key; keep private |
| `DJANGO_DEBUG` | Set `True` for local development only |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated hostnames |
| `PG_NAME`, `PG_USER`, `PG_PASSWORD` | PostgreSQL connection settings |
| `PG_HOST`, `PG_PORT` | PostgreSQL host and port |
| `PAYTM_MERCHANT_ID` | Paytm sandbox merchant ID |
| `PAYTM_MERCHANT_KEY` | Paytm sandbox merchant key |
| `PAYTM_CALLBACK_URL` | Callback URL; local default path is shown in the example file |

Never commit your real `.env` file or payment credentials. Any payment credential previously committed to this repository should be rotated with the provider; deleting it from the latest source does not remove it from Git history.

### 5. Apply migrations and start the server

```bash
python manage.py migrate
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

## Security and Development Notes

- Django now requires `SECRET_KEY` to be supplied through the environment.
- `DEBUG` defaults to `False`; configure `DJANGO_ALLOWED_HOSTS` for the hostnames you use.
- Paytm credentials are loaded from environment variables. Checkout returns a configuration error until the required sandbox variables are set.
- The payment callback endpoint verifies the checksum and uses the route registered at `/shop/handlerequest/`.
- The committed local SQLite database file is not used by the active PostgreSQL settings and is excluded from the repository going forward.
- This is a learning project, not a production payment system. Do not process real customer payments with this code without a security review, provider-approved production configuration, and payment/order-state tests.
- Automated test coverage remains limited; add Django tests for search, checkout, callback verification, and order tracking.

## Screenshots

### Shopping Page

![Shopping Page](main_page.png)

---

This project is intended for learning and demonstration.
