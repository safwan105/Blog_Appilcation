from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models import Comment, Post

comments_bp = Blueprint('comments', __name__)

@comments_bp.route('/post/<int:post_id>', methods=['POST'])
@jwt_required()
# Create a new comment
def create_comment(post_id):
    try:
        # FIX: Convert to int
        current_user_id = int(get_jwt_identity())
        post = Post.query.get(post_id)
        
        if not post:
            return jsonify({'message': 'Post not found'}), 404
        
        data = request.get_json()
        
        if not data or not data.get('content'):
            return jsonify({'message': 'Comment content is required'}), 400
        
        new_comment = Comment(
            content=data['content'],
            user_id=current_user_id,
            post_id=post_id
        )
        
        db.session.add(new_comment)
        db.session.commit()
        
        return jsonify({
            'message': 'Comment added successfully',
            'comment': new_comment.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error: {str(e)}'}), 500

@comments_bp.route('/post/<int:post_id>', methods=['GET'])
# Get all comments for a post
def get_comments(post_id):
    try:
        post = Post.query.get(post_id)
        
        if not post:
            return jsonify({'message': 'Post not found'}), 404
        
        comments = Comment.query.filter_by(post_id=post_id).order_by(Comment.created_at.desc()).all()
        
        return jsonify({
            'comments': [comment.to_dict() for comment in comments]
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@comments_bp.route('/<int:comment_id>', methods=['GET'])
# Get single comment
def get_comment(comment_id):
    try:
        comment = Comment.query.get(comment_id)
        
        if not comment:
            return jsonify({'message': 'Comment not found'}), 404
        
        return jsonify({'comment': comment.to_dict()}), 200
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@comments_bp.route('/<int:comment_id>', methods=['PUT'])
@jwt_required()
# Update comment
def update_comment(comment_id):
    try:
        # Already correct - has int()
        current_user_id = int(get_jwt_identity())
        comment = Comment.query.filter_by(id=comment_id, user_id=current_user_id).first()
        
        if not comment:
            return jsonify({'message': 'Comment not found or unauthorized'}), 404
        
        data = request.get_json()
        
        if 'content' in data:
            comment.content = data['content']
        
        db.session.commit()
        
        return jsonify({
            'message': 'Comment updated successfully',
            'comment': comment.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error: {str(e)}'}), 500

@comments_bp.route('/<int:comment_id>', methods=['DELETE'])
@jwt_required()
# Delete comment
def delete_comment(comment_id):
    try:
        # FIX: Convert to int
        current_user_id = int(get_jwt_identity())
        comment = Comment.query.filter_by(id=comment_id, user_id=current_user_id).first()
        
        if not comment:
            return jsonify({'message': 'Comment not found or unauthorized'}), 404
        
        db.session.delete(comment)
        db.session.commit()
        
        return jsonify({'message': 'Comment deleted successfully'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error: {str(e)}'}), 500