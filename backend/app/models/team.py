from app import db
from datetime import datetime

class Team(db.Model):
    """Team model."""
    __tablename__ = 'teams'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    members = db.relationship('TeamMembership', backref='team', lazy=True, cascade='all, delete-orphan')
    projects = db.relationship('Project', backref='team', lazy=True, cascade='all, delete-orphan')
    tags = db.relationship('Tag', backref='team', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'id': self.id,
            'name': self.name,
            'owner_id': self.owner_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

class TeamMembership(db.Model):
    """Team membership model."""
    __tablename__ = 'team_memberships'
    
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), primary_key=True)
    team_id = db.Column(db.Integer, db.ForeignKey('teams.id'), primary_key=True)
    role = db.Column(db.String(50), default='member')  # owner, admin, member
    joined_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'user_id': self.user_id,
            'team_id': self.team_id,
            'role': self.role,
            'joined_at': self.joined_at.isoformat()
        }
