import pytest
from app import create_app
from app.extensions import db
from app.models import User, Post, Category, Comment
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()

@pytest.fixture
def app():
    """Create application for testing"""
    app = create_app()
    app.config.update({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'mysql+pymysql://root:root@localhost/blog_test_db',
        'JWT_SECRET_KEY': 'test-secret-key',
        'WTF_CSRF_ENABLED': False
    })
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    """Test client"""
    return app.test_client()

@pytest.fixture
def runner(app):
    """Test CLI runner"""
    return app.test_cli_runner()

@pytest.fixture
def auth_headers(client):
    """Get authentication headers"""
    # Register user
    client.post('/api/auth/register', json={
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'password123',
        'bio': 'Test user'
    })
    
    # Login
    response = client.post('/api/auth/login', json={
        'username': 'testuser',
        'password': 'password123'
    })
    
    token = response.json['access_token']
    return {'Authorization': f'Bearer {token}'}

@pytest.fixture
def auth_user_id(client, auth_headers):
    """Get the ID of the authenticated user"""
    response = client.get('/api/users/profile', headers=auth_headers)
    return response.json['user']['id']

@pytest.fixture
def sample_category(client, auth_headers):
    """Create a sample category"""
    response = client.post('/api/categories/', 
        headers=auth_headers,
        json={
            'name': 'Technology',
            'slug': 'technology',
            'description': 'Tech posts'
        })
    return response.json['category']['id']

@pytest.fixture
def sample_post(client, auth_headers, sample_category, auth_user_id):
    """Create a sample post by the authenticated user"""
    response = client.post('/api/posts/',
        headers=auth_headers,
        json={
            'title': 'Test Post',
            'slug': 'test-post',
            'content': 'Test content for testing',
            'excerpt': 'Test excerpt',
            'status': 'published',
            'category_id': sample_category
        })
    return response.json['post']['id']

@pytest.fixture
def sample_comment(client, auth_headers, sample_post):
    """Create a sample comment by the authenticated user"""
    response = client.post(f'/api/comments/post/{sample_post}',
        headers=auth_headers,
        json={
            'content': 'Test comment content'
        })
    return response.json['comment']['id']