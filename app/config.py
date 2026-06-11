import os

basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    # Clave secreta para seguridad (necesaria para sesiones de Flask y extensiones)
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'una-clave-secreta-muy-segura'
    
    # Configuración de la base de datos SQLite
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, '..', 'peliculas.db')
    
    # Desactivar el sistema de seguimiento de modificaciones de SQLAlchemy para ahorrar recursos
    SQLALCHEMY_TRACK_MODIFICATIONS = False
