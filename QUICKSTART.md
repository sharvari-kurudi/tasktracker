# QUICKSTART.md - Get Up and Running in 5 Minutes

## Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 15+

## Option 1: Docker (Fastest)

```bash
# Make sure Docker and Docker Compose are installed
docker-compose up
```

Access:
- Frontend: http://localhost:3000
- Backend: http://localhost:5000
- Database: localhost:5432

**Default credentials:**
- Database: `tasktracker` / `tasktracker`

## Option 2: Local Development

### Step 1: Backend Setup (Terminal 1)

```bash
cd backend
python -m venv venv

# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env

# Make sure PostgreSQL is running and create database:
# psql -U postgres -c "CREATE DATABASE tasktracker_dev;"
# psql -U postgres -c "CREATE USER tasktracker WITH PASSWORD 'tasktracker';"
# psql -U postgres -c "GRANT ALL PRIVILEGES ON DATABASE tasktracker_dev TO tasktracker;"

python run.py
```

Backend ready at: http://localhost:5000

### Step 2: Frontend Setup (Terminal 2)

```bash
cd frontend
npm install
cp .env.example .env
npm start
```

Frontend ready at: http://localhost:3000

## Testing the Application

1. **Register**: Go to `http://localhost:3000/register`
   - Create an account with any email and password

2. **Login**: Go to `http://localhost:3000/login`
   - Use credentials you just created

3. **Dashboard**: After login, see your task dashboard
   - Click buttons to explore the interface

## API Testing

Test the backend API directly:

```bash
# Register
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123",
    "first_name": "John",
    "last_name": "Doe"
  }'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "testpass123"
  }'

# Get current user (replace TOKEN with access_token from login)
curl -X GET http://localhost:5000/api/users/me \
  -H "Authorization: Bearer TOKEN"
```

## Database Setup (if not using Docker)

```bash
# Login to PostgreSQL
psql -U postgres

# Create database and user
CREATE DATABASE tasktracker_dev;
CREATE USER tasktracker WITH PASSWORD 'tasktracker';
GRANT ALL PRIVILEGES ON DATABASE tasktracker_dev TO tasktracker;
ALTER DATABASE tasktracker_dev OWNER TO tasktracker;

# Exit
\q
```

## Stopping Services

### Docker
```bash
docker-compose down
```

### Local
- Backend: Press `Ctrl+C` in backend terminal
- Frontend: Press `Ctrl+C` in frontend terminal

## Common Issues

### "Database connection refused"
- Make sure PostgreSQL is running
- Check DATABASE_URL in `.env`
- Verify database exists: `psql -l`

### "Port already in use"
- Backend (5000): Change `PORT=5001 python run.py`
- Frontend (3000): Change `PORT=3001 npm start`

### "npm modules not found"
- Delete `node_modules`: `rm -rf node_modules`
- Reinstall: `npm install`

### "Python packages missing"
- Reinstall requirements: `pip install -r requirements.txt`
- Make sure virtual environment is activated

## Next Steps

1. Read [DEVELOPMENT.md](./DEVELOPMENT.md) for detailed setup
2. Check [API.md](./API.md) for API documentation
3. Review [ARCHITECTURE.md](./ARCHITECTURE.md) for system design
4. See [CONTRIBUTING.md](./CONTRIBUTING.md) for development guidelines

## Project Structure

```
tasktracker/
├── backend/        # Python Flask API
├── frontend/       # React SPA
├── docker-compose.yml
├── README.md
├── DEVELOPMENT.md
├── API.md
└── ARCHITECTURE.md
```

## Quick Features

✅ User authentication (register/login)
✅ Create and manage tasks
✅ Organize tasks by projects
✅ Assign tasks to team members (coming soon)
✅ Task filtering and search
✅ Responsive design
✅ Real-time updates (coming soon)

## Useful Commands

```bash
# Backend - Run tests
cd backend && pytest

# Backend - Create admin user
cd backend && python manage.py create_admin

# Frontend - Run tests
cd frontend && npm test

# Frontend - Build for production
cd frontend && npm run build

# Docker - View logs
docker-compose logs -f backend
docker-compose logs -f frontend
```

## Support

- 📖 Read the documentation files
- 🐛 Check existing issues
- 💬 Create a new issue if you hit problems

Happy coding! 🚀
