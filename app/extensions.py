from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager

# Create extension objects
db = SQLAlchemy()        # Database
bcrypt = Bcrypt()        # Password encryption
jwt = JWTManager()       # JWT tokens for authentication