# Gym App

A small Flask + SQLite gym management demo app. Contains templates, static assets, and simple CRUD for members, trainers, classes, payments, and equipment.

Demo credentials: admin / 1234

See CONTRIBUTING.md for setup and development notes.
 
## Quickstart

1. Create a virtualenv and install dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Initialize and seed the database (optional):

```bash
python3 scripts/init_db.py
```

3. Run the app:

```bash
python3 app.py
```

4. Run tests:

```bash
pytest
```
