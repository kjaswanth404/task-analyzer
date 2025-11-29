// frontend/src/App.jsx
import React, { useState } from 'react'; // Import useState
import './App.css';
import TaskList from './components/TaskList';
import TaskForm from './components/TaskForm'; // Import the new TaskForm

function App() {
  // State used to force TaskList to reload when a new task is added
  const [reloadKey, setReloadKey] = useState(0);

  const handleTaskCreated = () => {
    // Increment the key to force a remount/re-render of TaskList, triggering a new fetch
    setReloadKey(prevKey => prevKey + 1);
  };

  return (
    <div className="container">
      <header>
        <h1>Task Analyzer</h1>
      </header>
      <main>
        {/* Pass the reloadKey to force re-render, and the callback function */}
        <TaskList key={reloadKey} /> 
        
        {/* Pass the callback function to the form */}
        <TaskForm onTaskCreated={handleTaskCreated} /> 
      </main>
    </div>
  );
}

export default App;