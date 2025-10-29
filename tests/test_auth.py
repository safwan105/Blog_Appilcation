import pytest

class TestAuthentication:
    """Test authentication endpoints"""
    
    def test_user_registration_success(self, client):
        """Test successful user registration"""
        response = client.post('/api/auth/register', json={
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'password123',
            'bio': 'New user bio'
        })
        
        assert response.status_code == 201
        assert response.json['message'] == 'User registered successfully'
        assert response.json['user']['username'] == 'newuser'
        assert response.json['user']['email'] == 'newuser@example.com'
        assert 'password' not in response.json['user']
    
    def test_registration_missing_fields(self, client):
        """Test registration with missing fields"""
        response = client.post('/api/auth/register', json={
            'username': 'testuser'
        })
        
        assert response.status_code == 400
        assert 'Missing required fields' in response.json['message']
    
    def test_registration_duplicate_username(self, client):
        """Test registration with duplicate username"""
        # Register first user
        client.post('/api/auth/register', json={
            'username': 'duplicate',
            'email': 'user1@example.com',
            'password': 'password123'
        })
        
        # Try to register with same username
        response = client.post('/api/auth/register', json={
            'username': 'duplicate',
            'email': 'user2@example.com',
            'password': 'password123'
        })
        
        assert response.status_code == 409
        assert 'Username already exists' in response.json['message']
    
    def test_registration_duplicate_email(self, client):
        """Test registration with duplicate email"""
        # Register first user
        client.post('/api/auth/register', json={
            'username': 'user1',
            'email': 'duplicate@example.com',
            'password': 'password123'
        })
        
        # Try to register with same email
        response = client.post('/api/auth/register', json={
            'username': 'user2',
            'email': 'duplicate@example.com',
            'password': 'password123'
        })
        
        assert response.status_code == 409
        assert 'Email already exists' in response.json['message']
    
    def test_login_success(self, client):
        """Test successful login"""
        # Register user
        client.post('/api/auth/register', json={
            'username': 'loginuser',
            'email': 'login@example.com',
            'password': 'password123'
        })
        
        # Login
        response = client.post('/api/auth/login', json={
            'username': 'loginuser',
            'password': 'password123'
        })
        
        assert response.status_code == 200
        assert response.json['message'] == 'Login successful'
        assert 'access_token' in response.json
        assert 'user' in response.json
    
    def test_login_wrong_password(self, client):
        """Test login with wrong password"""
        # Register user
        client.post('/api/auth/register', json={
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'password123'
        })
        
        # Try login with wrong password
        response = client.post('/api/auth/login', json={
            'username': 'testuser',
            'password': 'wrongpassword'
        })
        
        assert response.status_code == 401
        assert 'Invalid credentials' in response.json['message']
    
    def test_login_nonexistent_user(self, client):
        """Test login with non-existent user"""
        response = client.post('/api/auth/login', json={
            'username': 'nonexistent',
            'password': 'password123'
        })
        
        assert response.status_code == 401
        assert 'Invalid credentials' in response.json['message']
    
    def test_login_missing_credentials(self, client):
        """Test login with missing credentials"""
        response = client.post('/api/auth/login', json={
            'username': 'testuser'
        })
        
        assert response.status_code == 400
        assert 'Missing credentials' in response.json['message']