import pytest

class TestIntegration:
    """Integration tests - testing complete workflows"""
    
    def test_complete_blog_workflow(self, client):
        """Test complete workflow: register → login → create post → comment"""
        
        # 1. Register user
        register_response = client.post('/api/auth/register', json={
            'username': 'blogger',
            'email': 'blogger@example.com',
            'password': 'password123',
            'bio': 'I love blogging'
        })
        assert register_response.status_code == 201
        
        # 2. Login
        login_response = client.post('/api/auth/login', json={
            'username': 'blogger',
            'password': 'password123'
        })
        assert login_response.status_code == 200
        token = login_response.json['access_token']
        headers = {'Authorization': f'Bearer {token}'}
        
        # 3. Create category
        category_response = client.post('/api/categories/',
            headers=headers,
            json={
                'name': 'Tech',
                'slug': 'tech',
                'description': 'Technology posts'
            })
        assert category_response.status_code == 201
        category_id = category_response.json['category']['id']
        
        # 4. Create post
        post_response = client.post('/api/posts/',
            headers=headers,
            json={
                'title': 'My First Blog Post',
                'slug': 'my-first-blog-post',
                'content': 'This is my amazing first blog post!',
                'excerpt': 'First post',
                'status': 'published',
                'category_id': category_id
            })
        assert post_response.status_code == 201
        post_id = post_response.json['post']['id']
        
        # 5. Add comment
        comment_response = client.post(f'/api/comments/post/{post_id}',
            headers=headers,
            json={
                'content': 'Great first post!'
            })
        assert comment_response.status_code == 201
        
        # 6. View post with comments
        view_response = client.get(f'/api/posts/my-first-blog-post')
        assert view_response.status_code == 200
        assert view_response.json['post']['views'] == 1
        assert len(view_response.json['post']['comments']) == 1
    
    def test_multi_user_scenario(self, client):
        """Test scenario with multiple users"""
        
        # User 1: Create post
        client.post('/api/auth/register', json={
            'username': 'user1',
            'email': 'user1@example.com',
            'password': 'pass123'
        })
        login1 = client.post('/api/auth/login', json={
            'username': 'user1',
            'password': 'pass123'
        })
        token1 = login1.json['access_token']
        headers1 = {'Authorization': f'Bearer {token1}'}
        
        post_response = client.post('/api/posts/',
            headers=headers1,
            json={
                'title': 'User 1 Post',
                'slug': 'user1-post',
                'content': 'Content by user 1',
                'status': 'published'
            })
        post_id = post_response.json['post']['id']
        
        # User 2: Try to edit user 1's post (should fail)
        client.post('/api/auth/register', json={
            'username': 'user2',
            'email': 'user2@example.com',
            'password': 'pass123'
        })
        login2 = client.post('/api/auth/login', json={
            'username': 'user2',
            'password': 'pass123'
        })
        token2 = login2.json['access_token']
        headers2 = {'Authorization': f'Bearer {token2}'}
        
        update_response = client.put(f'/api/posts/{post_id}',
            headers=headers2,
            json={'title': 'Hacked!'})
        
        assert update_response.status_code == 404  # Unauthorized