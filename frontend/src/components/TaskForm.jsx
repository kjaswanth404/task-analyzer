// frontend/src/components/TaskForm.jsx
import React, { useState } from 'react';
import axios from 'axios';
import './TaskForm.css'; // We will create this CSS file next

const API_URL = "http://127.0.0.1:8000/api/tasks/";

const TaskForm = ({ onTaskCreated }) => {
    const [taskData, setTaskData] = useState({
        title: '',
        due_date: '',
        importance: 5, // Default importance
        estimated_hours: 1.0, // Default effort
    });
    const [error, setError] = useState('');
    const [success, setSuccess] = useState('');

    const handleChange = (e) => {
        const { name, value } = e.target;
        setTaskData(prevData => ({
            ...prevData,
            [name]: name === 'importance' || name === 'estimated_hours' ? parseFloat(value) : value,
        }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError('');
        setSuccess('');

        // Basic validation
        if (!taskData.title || !taskData.due_date) {
            setError('Title and Due Date are required.');
            return;
        }

        try {
            // Note: priority_score and dependencies are handled by the Django backend
            await axios.post(API_URL, taskData);
            
            setSuccess('Task created successfully!');
            
            // Clear the form
            setTaskData({
                title: '',
                due_date: '',
                importance: 5,
                estimated_hours: 1.0,
            });

            // Tell the parent component (App) to reload the task list
            if (onTaskCreated) {
                onTaskCreated();
            }

        } catch (err) {
            console.error("Task creation failed:", err.response ? err.response.data : err.message);
            setError('Failed to create task. Check the console for details.');
        }
    };

    return (
        <div className="task-form-container">
            <h2>Create New Task</h2>
            {error && <p className="form-error">{error}</p>}
            {success && <p className="form-success">{success}</p>}
            <form onSubmit={handleSubmit}>
                <div className="form-group">
                    <label htmlFor="title">Title</label>
                    <input
                        type="text"
                        id="title"
                        name="title"
                        value={taskData.title}
                        onChange={handleChange}
                        maxLength="200"
                        required
                    />
                </div>

                <div className="form-group">
                    <label htmlFor="due_date">Due Date</label>
                    <input
                        type="date"
                        id="due_date"
                        name="due_date"
                        value={taskData.due_date}
                        onChange={handleChange}
                        required
                    />
                </div>

                <div className="form-group">
                    <label htmlFor="importance">Importance (1-10)</label>
                    <input
                        type="range"
                        id="importance"
                        name="importance"
                        min="1"
                        max="10"
                        step="1"
                        value={taskData.importance}
                        onChange={handleChange}
                    />
                    <span>{taskData.importance}</span>
                </div>

                <div className="form-group">
                    <label htmlFor="estimated_hours">Estimated Effort (Hours)</label>
                    <input
                        type="number"
                        id="estimated_hours"
                        name="estimated_hours"
                        min="0.5"
                        step="0.5"
                        value={taskData.estimated_hours}
                        onChange={handleChange}
                    />
                    <span>{taskData.estimated_hours} hours</span>
                </div>

                <button type="submit" className="submit-btn">Add Task</button>
            </form>
        </div>
    );
};

export default TaskForm;