# Cinema Website

A small Flask cinema website with SQLAlchemy models for movies, screens, showtimes, customers, bookings and snacks. The pages currently display sample content; the booking and administration forms are not yet wired to the database.

## UC3M lab database setup (MariaDB)

The application uses the department's **MariaDB** server, via **Flask-SQLAlchemy** and **PyMySQL**. It does **not** use a local SQLite database.

1. Use a computer in the Telematic Engineering labs or [Aula Virtual](https://aulavirtual.lab.it.uc3m.es/). The university database server is not reachable from ordinary off-campus computers.
2. In the project directory, install the dependencies in your Python environment:
   ```bash
   python3 -m pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
4. Edit `.env` to replace `XX` and `YYYYYYYYY` with the username number and password assigned in your university email. The URI should look like:
   ```dotenv
   SQLALCHEMY_DATABASE_URI=mysql+pymysql://27_webapp_XX:YYYYYYYYY@mysql.lab.it.uc3m.es/27_webapp_XXa
   ```
   Pick the correct assigned database (`a`, `b`, `c` or `d`). If the password contains URI special characters such as `@`, `/` or `#`, percent-encode them in the connection string. **Never commit `.env` or share your database password.**
5. While connected to the lab network, initialise the tables once:
   ```bash
   python3 main.py
   ```
   This calls `db.create_all()`, creating missing tables; it does not overwrite existing data or migrate existing tables.
6. Start the website:
   ```bash
   python3 app.py
   ```
   Then open `http://127.0.0.1:5000/` in the lab computer's browser.

To check the database credentials separately, run `mysql -h mysql -u 27_webapp_XX -D 27_webapp_XXa -p` from a lab terminal (replace `XX` with your assigned number).

## Code layout

- `app.py` — Flask application factory and existing page routes; reads `.env` and initialises `db`.
- `models.py` — shared `db = SQLAlchemy(model_class=Base)` and database models using MariaDB-compatible column types.
- `main.py` — creates tables in the configured lab database.
- `templates/` and `static/` — HTML templates, styles and posters.

The connection lives in `.env`, not in source code. The existing homepage still uses sample movies until a real database-backed catalogue is implemented.
