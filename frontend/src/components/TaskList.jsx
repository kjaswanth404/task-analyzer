// frontend/src/components/TaskList.jsx
import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { format } from 'date-fns';
import './TaskList.css'; 

// IMPORTANT: Ensure your backend server (Django) is running on 8000
const API_URL = "http://127.0.0.1:8000/api/tasks/";

const TaskList = () => {
    const [tasks, setTasks] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        axios.get(API_URL)
            .then(response => {
                // Tasks are expected to be returned already sorted by priority_score from Django
                setTasks(response.data);
                setLoading(false);
            })
            .catch(err => {
                setError("Failed to fetch tasks. Ensure Django server is running.");
                setLoading(false);
                console.error("Error fetching tasks:", err);
            });
    }, []);

    if (loading) return <div>Loading tasks...</div>;
    if (error) return <div className="error-message">{error}</div>;

    return (
        <div className="task-list">
            <h2>Prioritized Tasks</h2>
            {tasks.length === 0 ? (
                <p style={{textAlign: 'center', color: '#666'}}>No tasks found. Add a new task below!</p>
            ) : (
                <div className="tasks-grid">
                    {tasks.map(task => (
                        <div key={task.id} className="task-card">
                            <div className="task-header">
                                <h3>{task.title}</h3>
                                <span className="score">Score: {task.priority_score}</span>
                            </div>
                            <p><strong>Due:</strong> {format(new Date(task.due_date), 'MMM d, yyyy')}</p>
                            <p><strong>Importance:</strong> {task.importance}/10</p>
                            <p><strong>Effort:</strong> {task.estimated_hours} hrs</p>
                            <button className="complete-btn">Complete</button>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
};

export default TaskList;