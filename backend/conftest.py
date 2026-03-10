"""
pytest configuration and fixtures
"""
import pytest
from app import create_app, db
from app.models.user import User

@pytest.fixture
def app():
    """Create application for testing."""
    app = create_app('testing')
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    """Test client."""
    return app.test_client()

@pytest.fixture
def test_user(app):
    """Create test user."""
    user = User(email='test@example.com', first_name='Test', last_name='User')
    user.set_password('testpassword123')
    db.session.add(user)
    db.session.commit()
    return user
