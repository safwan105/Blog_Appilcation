from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app.extensions import db
from app.models import Category

categories_bp = Blueprint('categories', __name__)

@categories_bp.route('/', methods=['POST'])
@jwt_required()
# Create a new category
def create_category():
    try:
        data = request.get_json()
        
        if not data or not data.get('name') or not data.get('slug'):
            return jsonify({'message': 'Name and slug are required'}), 400
        
        if Category.query.filter_by(slug=data['slug']).first():
            return jsonify({'message': 'Category slug already exists'}), 409
        
        new_category = Category(
            name=data['name'],
            slug=data['slug'],
            description=data.get('description', '')
        )
        
        db.session.add(new_category)
        db.session.commit()
        
        return jsonify({
            'message': 'Category created successfully',
            'category': new_category.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Error: {str(e)}'}), 500

@categories_bp.route('/', methods=['GET'])
# Get all categories
def get_categories():
    try:
        categories = Category.query.all()
        return jsonify({
            'categories': [category.to_dict() for category in categories]
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@categories_bp.route('/<int:category_id>', methods=['GET'])
# Get category by ID
def get_category(category_id):
    try:
        category = Category.query.get(category_id)
        
        if not category:
            return jsonify({'message': 'Category not found'}), 404
        
        return jsonify({'category': category.to_dict()}), 200
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500