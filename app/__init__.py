from flask import Flask, render_template
from app.config import Config
from app.models import db
from flask_migrate import Migrate
from app.routes import bp as api_bp

migrate = Migrate()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Inicializar las extensiones
    db.init_app(app)
    migrate.init_app(app, db)

    # Registrar blueprints (rutas)
    app.register_blueprint(api_bp)

    # Ruta de bienvenida
    @app.route('/')
    def index():
        from app.models import Pelicula
        # Obtenemos todas las películas para mostrarlas en la web
        peliculas = db.session.execute(db.select(Pelicula)).scalars().all()
        return render_template('index.html', peliculas=peliculas)

    return app
