from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_pyfile('config.py')

    db.init_app(app)
    # CONTRASEÑA
    from flask_login import LoginManager

    login_manager = LoginManager()
    login_manager.login_view = "auth.login"  # Redirección automática cuando no hay login
    login_manager.login_message = "Debes iniciar sesión para acceder."




    # Registrar el blueprint de estudiantes
    from app.estudiantes.routes import estudiantes_bp
    app.register_blueprint(estudiantes_bp)
    
        # ======================================
    #   REGISTRO DE BLUEPRINTS
    # ======================================
    from app.niveles.routes import niveles_bp
    app.register_blueprint(niveles_bp)
    
    # matricula
    from app.matriculas.routes import matriculas_bp
    app.register_blueprint(matriculas_bp)

    # dashboard
    from app.dashboard.routes import dashboard_bp
    app.register_blueprint(dashboard_bp)

    #  (Opcional) Ruta base para evitar 404 en la raíz
    @app.route('/')
    def home():
        return "UNIDAD EDUCATIVA 5 DE AGOSTO LAS NIEVES FUNCIONADO"
    

    return app



