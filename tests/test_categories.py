import pytest

class TestCategories:
    """Test category endpoints"""
    
    def test_create_category_success(self, client, auth_headers):
        """Test successful category creation"""
        response = client.post('/api/categories/',
            headers=auth_headers,
            json={
                'name': 'Programming',
                'slug': 'programming',
                'description': 'All about programming'
            })
        
        assert response.status_code == 201
        assert response.json['message'] == 'Category created successfully'
        assert response.json['category']['name'] == 'Programming'
    
    def test_create_category_without_auth(self, client):
        """Test category creation without authentication"""
        response = client.post('/api/categories/',
            json={
                'name': 'Test',
                'slug': 'test'
            })
        
        assert response.status_code == 401
    
    def test_create_category_duplicate_slug(self, client, auth_headers):
        """Test category with duplicate slug"""
        # Create first category
        client.post('/api/categories/',
            headers=auth_headers,
            json={
                'name': 'Category 1',
                'slug': 'duplicate',
                'description': 'First'
            })
        
        # Try duplicate
        response = client.post('/api/categories/',
            headers=auth_headers,
            json={
                'name': 'Category 2',
                'slug': 'duplicate',
                'description': 'Second'
            })
        
        assert response.status_code == 409
    
    def test_get_all_categories(self, client, sample_category):
        """Test getting all categories"""
        response = client.get('/api/categories/')
        
        assert response.status_code == 200
        assert 'categories' in response.json
        assert len(response.json['categories']) > 0
    
    def test_get_single_category(self, client, sample_category):
        """Test getting single category"""
        response = client.get(f'/api/categories/{sample_category}')
        
        assert response.status_code == 200
        assert 'category' in response.json