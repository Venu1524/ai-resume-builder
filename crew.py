import React, { useState, useEffect } from 'react';
import { fetchJobs } from '../services/api';
import { Briefcase, MapPin, ExternalLink, Activity } from 'lucide-react';

const JobSearch = () => {
  const [jobs, setJobs] = useState([]);
  const [isLoading, setIsLoading] = useState(false);

  useEffect(() => {
    const loadJobs = async () => {
      setIsLoading(true);
      try {
        const data = await fetchJobs();
        setJobs(data);
      } catch (err) {
        console.error("Failed to load jobs", err);
      } finally {
        setIsLoading(false);
      }
    };
    loadJobs();
  }, []);

  return (
    <div className="card fade-in" style={{ marginTop: '2rem' }}>
      <h2><Briefcase size={20} /> LinkedIn Job Matches</h2>
      
      {isLoading ? (
        <p style={{ color: 'var(--text-secondary)' }}>Searching jobs...</p>
      ) : (
        <div style={{ marginTop: '1.5rem' }}>
          {jobs.map(job => (
            <div key={job.id} className="job-card">
              <div className="job-header">
                <div>
                  <h3 className="job-title">{job.title}</h3>
                  <div className="job-company">{job.company}</div>
                </div>
                <div className="match-score">
                  <Activity size={14} /> {job.match_score}% Match
                </div>
              </div>
              
              <div className="job-meta">
                <span style={{ display: 'flex', alignItems: 'center', gap: '4px' }}>
                  <MapPin size={14} /> {job.location}
                </span>
              </div>
              
              <a href={job.apply_link} target="_blank" rel="noopener noreferrer" className="btn btn-secondary" style={{ width: 'auto', padding: '0.5rem 1rem', fontSize: '0.9rem' }}>
                Apply Now <ExternalLink size={14} />
              </a>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default JobSearch;
