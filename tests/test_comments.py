import pytest

class TestComments:
    """Test comment endpoints"""
    
    def test_create_comment_success(self, client, auth_headers, sample_post):
        """Test successful comment creation"""
        response = client.post(f'/api/comments/post/{sample_post}',
            headers=auth_headers,
            json={
                'content': 'Great post! Very informative.'
            })
        
        assert response.status_code == 201
        assert response.json['message'] == 'Comment added successfully'
        assert 'comment' in response.json
    
    def test_create_comment_without_auth(self, client, sample_post):
        """Test comment creation without authentication"""
        response = client.post(f'/api/comments/post/{sample_post}',
            json={
                'content': 'Test comment'
            })
        
        assert response.status_code == 401
    
    def test_create_comment_missing_content(self, client, auth_headers, sample_post):
        """Test comment creation without content"""
        response = client.post(f'/api/comments/post/{sample_post}',
            headers=auth_headers,
            json={})
        
        assert response.status_code == 400
    
    def test_create_comment_on_nonexistent_post(self, client, auth_headers):
        """Test comment on non-existent post"""
        response = client.post('/api/comments/post/99999',
            headers=auth_headers,
            json={
                'content': 'Test comment'
            })
        
        assert response.status_code == 404
    
    def test_get_comments_for_post(self, client, sample_post):
        """Test getting all comments for a post"""
        response = client.get(f'/api/comments/post/{sample_post}')
        
        assert response.status_code == 200
        assert 'comments' in response.json
        assert isinstance(response.json['comments'], list)
    
    def test_get_single_comment(self, client, auth_headers, sample_post, app):
        """Test getting single comment"""
        # First create a comment
        create_response = client.post(f'/api/comments/post/{sample_post}',
            headers=auth_headers,
            json={'content': 'Test comment'})
        
        comment_id = create_response.json['comment']['id']
        
        # Get the comment
        response = client.get(f'/api/comments/{comment_id}')
        
        assert response.status_code == 200
        assert 'comment' in response.json
    
    def test_update_own_comment(self, client, auth_headers, sample_post):
        """Test updating own comment"""
        # Create comment
        create_response = client.post(f'/api/comments/post/{sample_post}',
            headers=auth_headers,
            json={'content': 'Original content'})
        
        comment_id = create_response.json['comment']['id']
        
        # Update comment
        response = client.put(f'/api/comments/{comment_id}',
            headers=auth_headers,
            json={'content': 'Updated content'})
        
        assert response.status_code == 200
        assert response.json['message'] == 'Comment updated successfully'
    
    def test_delete_own_comment(self, client, auth_headers, sample_post):
        """Test deleting own comment"""
        # Create comment
        create_response = client.post(f'/api/comments/post/{sample_post}',
            headers=auth_headers,
            json={'content': 'Test comment'})
        
        comment_id = create_response.json['comment']['id']
        
        # Delete comment
        response = client.delete(f'/api/comments/{comment_id}',
            headers=auth_headers)
        
        assert response.status_code == 200
        assert 'deleted successfully' in response.json['message'].lower()