import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';

export const Header = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <header className="bg-blue-600 text-white shadow-lg">
      <div className="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
        <Link to="/" className="text-2xl font-bold">
          Task Tracker
        </Link>
        {user ? (
          <nav className="flex gap-4 items-center">
            <Link to="/dashboard" className="hover:text-blue-200">
              Dashboard
            </Link>
            <Link to="/tasks" className="hover:text-blue-200">
              Tasks
            </Link>
            <Link to="/projects" className="hover:text-blue-200">
              Projects
            </Link>
            <Link to="/teams" className="hover:text-blue-200">
              Teams
            </Link>
            <div className="border-l pl-4">
              <span className="text-sm">{user.email}</span>
              <button
                onClick={handleLogout}
                className="ml-4 px-3 py-1 bg-red-500 hover:bg-red-600 rounded text-sm"
              >
                Logout
              </button>
            </div>
          </nav>
        ) : (
          <nav className="flex gap-4">
            <Link to="/login" className="hover:text-blue-200">
              Login
            </Link>
            <Link to="/register" className="hover:text-blue-200">
              Register
            </Link>
          </nav>
        )}
      </div>
    </header>
  );
};
