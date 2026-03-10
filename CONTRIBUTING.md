# Contributing Guidelines

## Getting Started

1. Fork the repository
2. Clone your fork
3. Create a feature branch: `git checkout -b feature/your-feature-name`
4. Follow the setup instructions in [DEVELOPMENT.md](./DEVELOPMENT.md)

## Code Standards

### Python (Backend)
- Follow PEP 8
- Use type hints where possible
- Docstrings for all functions/classes
- Maximum line length: 100 characters
- Format with Black

### JavaScript/React (Frontend)
- Follow ESLint configuration
- Use functional components with hooks
- Use meaningful variable names
- Maximum line length: 100 characters
- Format with Prettier

## Commit Messages

Use clear, descriptive commit messages:
```
feat: Add task filtering by priority
fix: Resolve JWT token expiration issue
docs: Update API documentation
style: Format code with prettier
test: Add tests for task service
refactor: Reorganize component structure
```

## Pull Request Process

1. Update documentation if needed
2. Add tests for new functionality
3. Ensure all tests pass: `pytest` (backend) or `npm test` (frontend)
4. Request review from maintainers
5. Address feedback and push updates
6. Merge after approval

## Testing

### Backend
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_auth.py

# Run specific test
pytest tests/test_auth.py::test_login
```

### Frontend
```bash
# Run tests in watch mode
npm test

# Run with coverage
npm test -- --coverage
```

## Code Review Checklist

- [ ] Code follows style guidelines
- [ ] Tests are included for new features
- [ ] Documentation is updated
- [ ] No hardcoded credentials
- [ ] Error handling is appropriate
- [ ] Performance implications considered
- [ ] Security best practices followed

## Reporting Issues

Include the following when reporting bugs:
- Description of the issue
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment (OS, Python/Node version, etc.)
- Error messages or screenshots

## Feature Requests

When requesting features:
- Use descriptive title
- Explain the use case
- Show how it would be used
- Suggest implementation approach if possible

## Coding Best Practices

### Backend
```python
# Good: Clear function with docstring
def create_task(user_id: int, task_data: dict) -> Task:
    """Create a new task for the user."""
    task = Task(
        title=task_data['title'],
        created_by_user_id=user_id
    )
    db.session.add(task)
    db.session.commit()
    return task

# Bad: Unclear, no error handling
def create_task(uid, data):
    t = Task(title=data['title'], created_by_user_id=uid)
    db.session.add(t)
    db.session.commit()
    return t
```

### Frontend
```javascript
// Good: Clear variable names, proper error handling
const handleTaskCreation = async (formData) => {
  try {
    const response = await taskService.createTask(formData);
    setTasks([...tasks, response.data.task]);
    setSuccessMessage('Task created successfully');
  } catch (error) {
    setErrorMessage(error.response?.data?.error || 'Failed to create task');
  }
};

// Bad: Unclear, no error handling
const handleClick = async (data) => {
  const res = await taskService.createTask(data);
  setTasks([...tasks, res.data.task]);
};
```

## Development Environment

### Pre-commit Hooks (Optional but Recommended)

Create `.git/hooks/pre-commit`:
```bash
#!/bin/bash
# Backend linting
cd backend && pylint app/ || exit 1
# Frontend linting
cd ../frontend && npm run lint || exit 1
```

## Communication

- Use GitHub Issues for discussions
- Join project Slack/Discord for real-time chat
- Weekly standup meetings (if applicable)

## License

By contributing, you agree that your contributions will be licensed under the same license as this project.

---

Thank you for contributing! 🎉
