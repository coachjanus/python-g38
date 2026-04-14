from flask import Flask, render_template, request, redirect, url_for
from .pages import bp as pages_bp

# app = Flask(__name__)

def create_app():
    # Additional configuration can be added here
    app = Flask(__name__, instance_relative_config=True)\
    
    app.register_blueprint(pages_bp)    
    
    # @app.route('/')
    # def home():
    #     # return render_template('home.html')
    #     return "Home Page"
    
    
    # @app.route('/about')
    # def about():
    #     # return render_template('about.html')
    #     return "About Page"

    return app
