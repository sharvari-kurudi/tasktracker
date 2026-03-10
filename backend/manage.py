"""
Database initialization and migration utilities.
"""
from flask_migrate import Migrate, MigrateCommand
from flask_script import Manager
from app import create_app, db

app = create_app()
migrate = Migrate(app, db)
manager = Manager(app)
manager.add_command('db', MigrateCommand)

@manager.command
def create_admin():
    """Create an admin user."""
    from app.models.user import User
    email = input("Enter admin email: ")
    password = input("Enter admin password: ")
    
    if User.query.filter_by(email=email).first():
        print("User already exists")
        return
    
    admin = User(email=email, first_name="Admin", last_name="User")
    admin.set_password(password)
    db.session.add(admin)
    db.session.commit()
    print(f"Admin user {email} created successfully")

if __name__ == '__main__':
    manager.run()
