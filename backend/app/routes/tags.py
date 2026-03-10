from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.tag import Tag

tags_bp = Blueprint('tags', __name__)

@tags_bp.route('', methods=['GET'])
@jwt_required()
def get_tags():
    """Get all tags for the authenticated user/team."""
    user_id = get_jwt_identity()
    team_id = request.args.get('team_id', type=int)
    
    query = Tag.query.filter_by(user_id=user_id)
    
    if team_id:
        query = query.filter_by(team_id=team_id)
    
    tags = query.all()
    
    return jsonify({'tags': [tag.to_dict() for tag in tags]}), 200

@tags_bp.route('', methods=['POST'])
@jwt_required()
def create_tag():
    """Create a new tag."""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    if not data or not data.get('name'):
        return jsonify({'error': 'Tag name is required'}), 400
    
    tag = Tag(
        name=data['name'],
        user_id=user_id,
        team_id=data.get('team_id')
    )
    
    db.session.add(tag)
    db.session.commit()
    
    return jsonify({
        'message': 'Tag created successfully',
        'tag': tag.to_dict()
    }), 201
