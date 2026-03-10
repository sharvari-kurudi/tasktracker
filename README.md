# Task Tracker Web Application

A comprehensive task management web application built with Python (Flask), React, and PostgreSQL.

## Project Structure

```
tasktracker/
├── backend/                 # Python Flask API
│   ├── app/
│   │   ├── models/         # Database models
│   │   ├── routes/         # API endpoints
│   │   └── services/       # Business logic
│   ├── migrations/         # Database migrations
│   ├── requirements.txt    # Python dependencies
│   ├── config.py          # Configuration
│   ├── run.py             # Entry point
│   └── Dockerfile         # Backend container
├── frontend/               # React SPA
│   ├── src/
│   │   ├── components/    # Reusable UI components
│   │   ├── pages/         # Page components
│   │   ├── services/      # API services
│   │   ├── context/       # React context
│   │   ├── hooks/         # Custom hooks
│   │   └── App.js         # Root component
│   ├── package.json       # Node dependencies
│   ├── .env.example       # Environment variables
│   └── Dockerfile         # Frontend container
├── docker-compose.yml      # Multi-container setup
└── README.md              # This file
```

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- Docker & Docker Compose (optional)

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a Python virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   ```

5. Run the development server:
   ```bash
   python run.py
   ```

The backend API will be available at `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   ```

4. Start the development server:
   ```bash
   npm start
   ```

The frontend will be available at `http://localhost:3000`

### Using Docker Compose

To run the entire application with Docker:

```bash
docker-compose up
```

This will start:
- PostgreSQL database on port 5432
- Backend API on port 5000
- Frontend on port 3000

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login
- `POST /api/auth/refresh-token` - Refresh JWT

### Tasks
- `POST /api/tasks` - Create task
- `GET /api/tasks` - Get all tasks
- `GET /api/tasks/:id` - Get task by ID
- `PUT /api/tasks/:id` - Update task
- `PATCH /api/tasks/:id/status` - Update task status
- `DELETE /api/tasks/:id` - Delete task

### Projects
- `POST /api/projects` - Create project
- `GET /api/projects` - Get all projects
- `GET /api/projects/:id` - Get project by ID
- `PUT /api/projects/:id` - Update project
- `DELETE /api/projects/:id` - Delete project

### Teams
- `POST /api/teams` - Create team
- `GET /api/teams` - Get user's teams
- `POST /api/teams/:id/invite` - Invite member
- `DELETE /api/teams/:id/members/:user_id` - Remove member

### Tags
- `GET /api/tags` - Get all tags
- `POST /api/tags` - Create tag

### Users
- `GET /api/users/me` - Get current user
- `PUT /api/users/me` - Update profile

## Database Schema

The application uses PostgreSQL with the following key tables:
- `users` - User accounts
- `teams` - Team management
- `team_memberships` - User-team relationships
- `projects` - Projects
- `tasks` - Tasks
- `tags` - Tags
- `task_tags` - Task-tag associations
- `reminders` - Task reminders

## Development

### Running Tests

Backend:
```bash
cd backend
pytest
```

Frontend:
```bash
cd frontend
npm test
```

### Code Style

Backend uses PEP 8 standards. Frontend uses ESLint and Prettier.

## Features

- ✅ User authentication & authorization
- ✅ Task management (CRUD)
- ✅ Project organization
- ✅ Task prioritization & status tracking
- ✅ Team collaboration
- ✅ Task filtering & search
- ✅ Responsive design
- ✅ JWT-based security

## Future Enhancements

- Real-time notifications
- Advanced reporting & analytics
- Time tracking
- Third-party integrations
- Mobile app
- Recurring tasks
- Gantt charts

## License

MIT License - See LICENSE file for details

## Support

For issues or questions, please open an issue on the project repository.
