import React, { useState } from 'react';
import ReactMarkdown from 'react-markdown';
import { FileText, Download, BarChart, Compass } from 'lucide-react';

const OutputDisplay = ({ data }) => {
  const [activeTab, setActiveTab] = useState('resume');

  if (!data) {
    return (
      <div className="card fade-in" style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', minHeight: '400px' }}>
        <p style={{ color: 'var(--text-secondary)' }}>Awaiting generation...</p>
      </div>
    );
  }

  const renderContent = () => {
    switch (activeTab) {
      case 'resume':
        return <ReactMarkdown className="markdown-body">{data.resume}</ReactMarkdown>;
      case 'ats':
        return <ReactMarkdown className="markdown-body">{data.ats_report}</ReactMarkdown>;
      case 'plan':
        return <ReactMarkdown className="markdown-body">{data.improvement_plan}</ReactMarkdown>;
      default:
        return null;
    }
  };

  const getPdfPath = () => {
    // Assuming backend serves them statically or we provide the path.
    // For this assignment, we'll just mock the download action as the backend returns the file path.
    alert("PDFs are available in the backend 'output' folder!");
  };

  return (
    <div className="card fade-in">
      <div className="tabs">
        <button 
          className={`tab-btn ${activeTab === 'resume' ? 'active' : ''}`}
          onClick={() => setActiveTab('resume')}
        >
          <FileText size={16} style={{ display: 'inline', marginRight: '5px' }} />
          Resume
        </button>
        <button 
          className={`tab-btn ${activeTab === 'ats' ? 'active' : ''}`}
          onClick={() => setActiveTab('ats')}
        >
          <BarChart size={16} style={{ display: 'inline', marginRight: '5px' }} />
          ATS Report
        </button>
        <button 
          className={`tab-btn ${activeTab === 'plan' ? 'active' : ''}`}
          onClick={() => setActiveTab('plan')}
        >
          <Compass size={16} style={{ display: 'inline', marginRight: '5px' }} />
          Improvement Plan
        </button>
      </div>

      <div style={{ marginBottom: '1.5rem', minHeight: '400px' }}>
        {renderContent()}
      </div>

      <div style={{ borderTop: '1px solid var(--border)', paddingTop: '1.5rem' }}>
        <button className="btn btn-secondary" onClick={getPdfPath}>
          <Download size={18} /> Download PDFs
        </button>
      </div>
    </div>
  );
};

export default OutputDisplay;
