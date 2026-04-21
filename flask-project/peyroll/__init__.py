import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect

db = SQLAlchemy()
login_manager = LoginManager()
csrf = CSRFProtect()
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'

def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    
    # Configure the SQLite database
    # The database file will be stored in the instance folder
    app.config.from_mapping(
        SECRET_KEY='dev',
        SQLALCHEMY_DATABASE_URI=f"sqlite:///{os.path.join(app.instance_path, 'payroll.db')}",
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )

    if test_config is None:
        app.config.from_pyfile('config.py', silent=True)
    else:
        app.config.from_mapping(test_config)

    # ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # Initialize the extension with the app
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    
    from peyroll.models import User
    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))
    
    from peyroll import pages, auth, models
    app.register_blueprint(pages.bp)
    app.register_blueprint(auth.bp)

    # Create database tables
    with app.app_context():
        db.create_all()

    return app


