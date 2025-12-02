import os

# Clave secreta para formularios
SECRET_KEY = "clave_secreta"

# Ruta de la base de datos SQLite
basedir = os.path.abspath(os.path.dirname(__file__))
SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'colegio.db')
SQLALCHEMY_TRACK_MODIFICATIONS = False
