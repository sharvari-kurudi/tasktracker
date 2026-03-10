from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.team import Team, TeamMembership
from app.models.user import User

teams_bp = Blueprint('teams', __name__)

@teams_bp.route('', methods=['POST'])
@jwt_required()
def create_team():
    """Create a new team."""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    if not data or not data.get('name'):
        return jsonify({'error': 'Team name is required'}), 400
    
    team = Team(name=data['name'], owner_id=user_id)
    db.session.add(team)
    db.session.flush()
    
    # Add owner as a member
    membership = TeamMembership(user_id=user_id, team_id=team.id, role='owner')
    db.session.add(membership)
    db.session.commit()
    
    return jsonify({
        'message': 'Team created successfully',
        'team': team.to_dict()
    }), 201

@teams_bp.route('', methods=['GET'])
@jwt_required()
def get_teams():
    """Get teams the user belongs to."""
    user_id = get_jwt_identity()
    
    memberships = TeamMembership.query.filter_by(user_id=user_id).all()
    teams = [membership.team.to_dict() for membership in memberships]
    
    return jsonify({'teams': teams}), 200

@teams_bp.route('/<int:team_id>', methods=['GET'])
@jwt_required()
def get_team(team_id):
    """Get team details."""
    user_id = get_jwt_identity()
    team = Team.query.get(team_id)
    
    if not team:
        return jsonify({'error': 'Team not found'}), 404
    
    membership = TeamMembership.query.filter_by(user_id=user_id, team_id=team_id).first()
    if not membership:
        return jsonify({'error': 'Unauthorized'}), 403
    
    team_data = team.to_dict()
    team_data['members'] = [
        {
            'user_id': m.user_id,
            'user_email': m.user.email,
            'user_name': f"{m.user.first_name} {m.user.last_name}",
            'role': m.role,
            'joined_at': m.joined_at.isoformat()
        }
        for m in team.members
    ]
    
    return jsonify(team_data), 200

@teams_bp.route('/<int:team_id>/invite', methods=['POST'])
@jwt_required()
def invite_member(team_id):
    """Invite a user to a team."""
    user_id = get_jwt_identity()
    team = Team.query.get(team_id)
    
    if not team:
        return jsonify({'error': 'Team not found'}), 404
    
    if team.owner_id != user_id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    data = request.get_json()
    
    if not data or not data.get('email'):
        return jsonify({'error': 'Email is required'}), 400
    
    user = User.query.filter_by(email=data['email']).first()
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    existing = TeamMembership.query.filter_by(user_id=user.id, team_id=team_id).first()
    if existing:
        return jsonify({'error': 'User is already a member of this team'}), 400
    
    role = data.get('role', 'member')
    membership = TeamMembership(user_id=user.id, team_id=team_id, role=role)
    db.session.add(membership)
    db.session.commit()
    
    # TODO: Send invitation email
    
    return jsonify({'message': 'User invited successfully'}), 201

@teams_bp.route('/<int:team_id>/members/<int:member_id>', methods=['DELETE'])
@jwt_required()
def remove_member(team_id, member_id):
    """Remove a member from a team."""
    user_id = get_jwt_identity()
    team = Team.query.get(team_id)
    
    if not team:
        return jsonify({'error': 'Team not found'}), 404
    
    if team.owner_id != user_id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    membership = TeamMembership.query.filter_by(user_id=member_id, team_id=team_id).first()
    
    if not membership:
        return jsonify({'error': 'Member not found'}), 404
    
    db.session.delete(membership)
    db.session.commit()
    
    return jsonify({'message': 'Member removed successfully'}), 200

@teams_bp.route('/<int:team_id>/members/<int:member_id>/role', methods=['PATCH'])
@jwt_required()
def update_member_role(team_id, member_id):
    """Update a member's role."""
    user_id = get_jwt_identity()
    team = Team.query.get(team_id)
    
    if not team:
        return jsonify({'error': 'Team not found'}), 404
    
    if team.owner_id != user_id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    membership = TeamMembership.query.filter_by(user_id=member_id, team_id=team_id).first()
    
    if not membership:
        return jsonify({'error': 'Member not found'}), 404
    
    data = request.get_json()
    
    if not data or not data.get('role'):
        return jsonify({'error': 'Role is required'}), 400
    
    membership.role = data['role']
    db.session.commit()
    
    return jsonify({
        'message': 'Member role updated successfully',
        'membership': membership.to_dict()
    }), 200
