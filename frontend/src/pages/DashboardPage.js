import React, { useState, useEffect } from 'react';
import { taskService } from '../services/taskService';
import { TaskCard } from '../components/TaskCard';

export const DashboardPage = () => {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchTasks();
  }, []);

  const fetchTasks = async () => {
    try {
      setLoading(true);
      const response = await taskService.getTasks({ limit: 10, sort_by: 'due_date' });
      setTasks(response.data.tasks);
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to fetch tasks');
    } finally {
      setLoading(false);
    }
  };

  const todayTasks = tasks.filter(
    (t) => new Date(t.due_date).toDateString() === new Date().toDateString()
  );

  const overdueTasks = tasks.filter((t) => new Date(t.due_date) < new Date() && t.status !== 'done');

  const doneTasks = tasks.filter((t) => t.status === 'done');

  return (
    <div className="max-w-7xl mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Dashboard</h1>

      {error && (
        <div className="rounded-md bg-red-50 p-4 mb-6">
          <p className="text-sm text-red-700">{error}</p>
        </div>
      )}

      {loading ? (
        <div className="flex justify-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="bg-blue-50 p-6 rounded-lg">
            <h2 className="text-lg font-semibold text-blue-900 mb-2">Tasks Due Today</h2>
            <p className="text-3xl font-bold text-blue-600">{todayTasks.length}</p>
          </div>
          <div className="bg-red-50 p-6 rounded-lg">
            <h2 className="text-lg font-semibold text-red-900 mb-2">Overdue Tasks</h2>
            <p className="text-3xl font-bold text-red-600">{overdueTasks.length}</p>
          </div>
          <div className="bg-green-50 p-6 rounded-lg">
            <h2 className="text-lg font-semibold text-green-900 mb-2">Completed Tasks</h2>
            <p className="text-3xl font-bold text-green-600">{doneTasks.length}</p>
          </div>
        </div>
      )}

      <div className="bg-white p-6 rounded-lg shadow">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">Recent Tasks</h2>
        {tasks.length === 0 ? (
          <p className="text-gray-500">No tasks found. Create one to get started!</p>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {tasks.map((task) => (
              <TaskCard
                key={task.id}
                task={task}
                onEdit={() => {}}
                onDelete={() => {}}
                onStatusChange={() => {}}
              />
            ))}
          </div>
        )}
      </div>
    </div>
  );
};
