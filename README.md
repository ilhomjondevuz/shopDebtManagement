# ShopDebtManagement

**ShopDebtManagement** is a web-based application designed to manage shop debts, debtors, payments, and financial records efficiently.

The application helps shop owners track customer debts, manage payments, monitor overdue debts, and generate financial reports.

## Technologies

- **Python** — Backend programming language
- **Django** — Web framework
- **SQLite** — Database
- **HTML5 / CSS3** — Frontend
- **Bootstrap 5.3.3** — Responsive UI framework
- **Bootstrap Icons** — Icon library
- **JavaScript** — Frontend interactions
- **Docker** — Application containerization
- **Docker Compose** — Container orchestration

## Project Structure

```text
shopDebtManagement/
│
├── apps/
│   ├── account/       # User authentication and accounts
│   ├── debt/          # Debt management
│   ├── debtor/        # Debtor management
│   ├── payment/       # Payment management
│   ├── shopping/      # Shopping management
│   └── __init__.py
│
├── core/              # Project configuration
├── media/             # Uploaded media files
├── static/            # Static files (CSS, JS, images)
├── templates/         # HTML templates
│
├── .dockerignore      # Docker build exclusions
├── .env               # Environment variables
├── .env.example       # Environment variables example
├── .gitignore         # Git exclusions
├── db.sqlite3         # SQLite database
│
├── docker-compose.yml # Docker Compose configuration
├── Dockerfile         # Docker image configuration
├── manage.py          # Django management utility
├── requirements.txt   # Python dependencies
└── README.md          # Project documentation
```

## Features

### Dashboard
- Overview of financial information.
- Total debts and payments.
- Current outstanding debts.

### Debtor Management
- Add new debtors.
- Edit debtor information.
- Search and filter debtors.
- Manage debtor records.

### Debt Management
- Register new debts.
- Track debt history.
- Monitor outstanding balances.
- Manage debt due dates.

### Payment Management
- Record customer payments.
- Track payment history.
- Calculate remaining debt.

### Reports & Statistics
- Financial reports.
- Weekly payment statistics.
- Debt and payment analysis.
- Overdue debt monitoring.

### User Management
- User authentication.
- Access control.
- Superuser management.

### Responsive Interface
- Bootstrap-based design.
- Mobile-friendly interface.
- Responsive dashboard and tables.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/ilhomjondevuz/shopDebtManagement.git

cd shopDebtManagement
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

Linux / macOS:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create `.env` from `.env.example`:

```bash
cp .env.example .env
```

Configure your environment variables inside `.env`.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create a superuser

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## Docker Deployment

Build and start containers in the background:

```bash
docker compose up --build -d
```

View running containers:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs -f
```

Stop containers:

```bash
docker compose down
```

## Environment Variables

Application configuration is managed through environment variables.

See `.env.example` for the required configuration.

**Important:** Never commit `.env` files or sensitive credentials to GitHub.

## Author

**Ilhomjon Raximov**

- GitHub: [ilhomjondevuz](https://github.com/ilhomjondevuz)

## License

This project is developed for shop debt management purposes.