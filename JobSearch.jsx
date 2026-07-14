import React, { useState, useEffect } from 'react';
import Dashboard from './pages/Dashboard';
import { Moon, Sun } from 'lucide-react';
import './index.css';

function App() {
  const [theme, setTheme] = useState('dark');

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
  }, [theme]);

  const toggleTheme = () => {
    setTheme(prev => prev === 'dark' ? 'light' : 'dark');
  };

  return (
    <div className="dashboard-container fade-in">
      <header>
        <h1>AI Resume Builder</h1>
        <button onClick={toggleTheme} className="theme-toggle" aria-label="Toggle Theme">
          {theme === 'dark' ? <Sun size={20} /> : <Moon size={20} />}
        </button>
      </header>
      
      <main>
        <Dashboard />
      </main>
    </div>
  );
}

export default App;
