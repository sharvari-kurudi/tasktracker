from app import db
from datetime import datetime

class Reminder(db.Model):
    """Reminder model."""
    __tablename__ = 'reminders'
    
    id = db.Column(db.Integer, primary_key=True)
    task_id = db.Column(db.Integer, db.ForeignKey('tasks.id'), nullable=False)
    remind_at = db.Column(db.DateTime, nullable=False)
    sent = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'id': self.id,
            'task_id': self.task_id,
            'remind_at': self.remind_at.isoformat(),
            'sent': self.sent,
            'created_at': self.created_at.isoformat()
        }
