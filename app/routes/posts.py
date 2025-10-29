from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models import Post
from sqlalchemy import or_

posts_bp = Blueprint('posts', __name__)

@posts_bp.route('/', methods=['POST'])
@jwt_required()
# Create a new post
def create_post():
    try:
        current_user_id = int(get_jwt_identity())
        data = request.get_json()
        
        if not data or not data.get('title') or not data.get('content') or not data.get('slug'):
            return jsonify({'message': 'Title, content, and slug are required'}), 400
        
        if Post.query.filter_by(slug=data['slug']).first():
            return jsonify({'message': 'Post slug already exists'}), 409
        
        new_post = Post(
            title=data['title'],
            slug=data['slug'],
            content=data['content'],
            excerpt=data.get('excerpt', ''),
            featured_image=data.get('featured_image', ''),
            status=data.get('status', 'draft'),
            category_id=data.get('category_id'),
            user_id=current_user_id
        )
        
        db.session.add(new_post)
        db.session.commit()
        
        return jsonify({
            'message': 'Post created successfully',
            'post': new_post.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error: {str(e)}'}), 500

@posts_bp.route('/', methods=['GET'])
# Get all posts with pagination and filters
def get_posts():
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        status = request.args.get('status', 'published')
        category_id = request.args.get('category_id', type=int)
        search = request.args.get('search', '')
        
        query = Post.query.filter_by(status=status)
        
        if category_id:
            query = query.filter_by(category_id=category_id)
        
        if search:
            query = query.filter(
                or_(
                    Post.title.contains(search),
                    Post.content.contains(search)
                )
            )
        
        query = query.order_by(Post.created_at.desc())
        
        pagination = query.paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'posts': [post.to_dict() for post in pagination.items],
            'total': pagination.total,
            'page': page,
            'per_page': per_page,
            'pages': pagination.pages
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@posts_bp.route('/<string:slug>', methods=['GET'])
# Get post by slug
def get_post(slug):
    try:
        post = Post.query.filter_by(slug=slug).first()
        
        if not post:
            return jsonify({'message': 'Post not found'}), 404
        
        post.views += 1
        db.session.commit()
        
        return jsonify({'post': post.to_dict(include_comments=True)}), 200
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@posts_bp.route('/id/<int:post_id>', methods=['GET'])
# Get post by ID
def get_post_by_id(post_id):
    try:
        post = Post.query.get(post_id)
        
        if not post:
            return jsonify({'message': 'Post not found'}), 404
        
        post.views += 1
        db.session.commit()
        
        return jsonify({'post': post.to_dict(include_comments=True)}), 200
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@posts_bp.route('/my-posts', methods=['GET'])
@jwt_required()
# Get current user's posts
def get_my_posts():
    try:
        # FIX: Convert to int
        current_user_id = int(get_jwt_identity())
        posts = Post.query.filter_by(user_id=current_user_id).order_by(Post.created_at.desc()).all()
        
        return jsonify({
            'posts': [post.to_dict() for post in posts]
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@posts_bp.route('/<int:post_id>', methods=['PUT'])
@jwt_required()
# Update post
def update_post(post_id):
    try:
        # covert to int
        current_user_id = int(get_jwt_identity())
        post = Post.query.filter_by(id=post_id, user_id=current_user_id).first()
        
        if not post:
            return jsonify({'message': 'Post not found or unauthorized'}), 404
        
        data = request.get_json()
        
        if 'title' in data:
            post.title = data['title']
        if 'slug' in data and data['slug'] != post.slug:
            if Post.query.filter_by(slug=data['slug']).first():
                return jsonify({'message': 'Slug already exists'}), 409
            post.slug = data['slug']
        if 'content' in data:
            post.content = data['content']
        if 'excerpt' in data:
            post.excerpt = data['excerpt']
        if 'featured_image' in data:
            post.featured_image = data['featured_image']
        if 'status' in data:
            post.status = data['status']
        if 'category_id' in data:
            post.category_id = data['category_id']
        
        db.session.commit()
        
        return jsonify({
            'message': 'Post updated successfully',
            'post': post.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error: {str(e)}'}), 500

@posts_bp.route('/<int:post_id>', methods=['DELETE'])
@jwt_required()
# Delete post
def delete_post(post_id):
    try:
        # FIX: Convert to int
        current_user_id = int(get_jwt_identity())
        post = Post.query.filter_by(id=post_id, user_id=current_user_id).first()
        
        if not post:
            return jsonify({'message': 'Post not found or unauthorized'}), 404
        
        db.session.delete(post)
        db.session.commit()
        
        return jsonify({'message': 'Post deleted successfully'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error: {str(e)}'}), 500