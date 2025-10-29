import pytest

class TestUsers:
    """Test user profile endpoints"""
    
    def test_get_profile(self, client, auth_headers):
        """Test getting user profile"""
        response = client.get('/api/users/profile',
            headers=auth_headers)
        
        assert response.status_code == 200
        assert 'user' in response.json
        assert response.json['user']['username'] == 'testuser'
    
    def test_get_profile_without_auth(self, client):
        """Test getting profile without authentication"""
        response = client.get('/api/users/profile')
        
        assert response.status_code == 401
    
    def test_update_profile(self, client, auth_headers):
        """Test updating user profile"""
        response = client.put('/api/users/profile',
            headers=auth_headers,
            json={
                'bio': 'Updated bio',
                'email': 'newemail@example.com'
            })
        
        assert response.status_code == 200
        assert response.json['user']['bio'] == 'Updated bio'