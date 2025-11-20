import os

SECRET_KEY = os.environ.get('GYM_SECRET_KEY', 'dev-secret-key')
DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'gym_system.db')
