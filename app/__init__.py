from flask import Flask, jsonify
from flask_cors import CORS
from app.extensions import db, bcrypt, jwt
import os
from dotenv import load_dotenv
from datetime import timedelta

# Load environment variables
load_dotenv()

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'mysql+pymysql://root:root@localhost/blog_db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'a611764712e2f0526c3d1a0152ec1ac1d63578bc9ed3dadd7b6173360eb20b72')
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'flask-secret-key-123')
    
    # FIX: Disable CSRF for JWT Bearer tokens
    app.config['JWT_COOKIE_CSRF_PROTECT'] = False
    
   
    # Initialize extensions
    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    CORS(app)
    
    # JWT error handlers
    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        return jsonify({'message': 'Token has expired', 'error': 'token_expired'}), 401
    
    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        return jsonify({'message': f'Signature verification failed: {str(error)}', 'error': 'invalid_token'}), 401
    
    @jwt.unauthorized_loader
    def missing_token_callback(error):
        return jsonify({'message': 'Request does not contain an access token', 'error': 'authorization_required'}), 401
    
    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.users import users_bp
    from app.routes.categories import categories_bp
    from app.routes.posts import posts_bp
    from app.routes.comments import comments_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(users_bp, url_prefix='/api/users')
    app.register_blueprint(categories_bp, url_prefix='/api/categories')
    app.register_blueprint(posts_bp, url_prefix='/api/posts')
    app.register_blueprint(comments_bp, url_prefix='/api/comments')
    
    # Welcome route
    @app.route('/')
    def home():
        return {
            'message': 'Welcome to Blog API',
            'version': '1.0',
            'endpoints': {
                'auth': '/api/auth/register, /api/auth/login',
                'posts': '/api/posts',
                'categories': '/api/categories',
                'users': '/api/users/profile',
                'comments': '/api/comments/post/<post_id>'
            }
        }
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({'message': 'Resource not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(e):
        return jsonify({'message': 'Internal server error'}), 500
    
    # Create database tables
    with app.app_context():
        db.create_all()
        print("✅ Database tables created successfully!")
    
    return app