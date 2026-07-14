import React, { useState } from 'react';
import { Upload, Sparkles, Loader2 } from 'lucide-react';

const FileUpload = ({ onSubmit, isLoading }) => {
  const [profile, setProfile] = useState('');
  const [jd, setJd] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!profile || !jd) return;
    onSubmit(profile, jd);
  };

  return (
    <div className="card fade-in">
      <h2><Upload size={20} /> Input Details</h2>
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="profile">Student Profile (Paste your resume text)</label>
          <textarea
            id="profile"
            className="form-control"
            rows={8}
            placeholder="Paste your skills, experience, education, etc..."
            value={profile}
            onChange={(e) => setProfile(e.target.value)}
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="jd">Job Description</label>
          <textarea
            id="jd"
            className="form-control"
            rows={8}
            placeholder="Paste the target job description..."
            value={jd}
            onChange={(e) => setJd(e.target.value)}
            required
          />
        </div>

        <button type="submit" className="btn" disabled={isLoading || !profile || !jd}>
          {isLoading ? (
            <><Loader2 size={18} className="spinner" /> Generating Resume...</>
          ) : (
            <><Sparkles size={18} /> Generate AI Resume</>
          )}
        </button>
      </form>
    </div>
  );
};

export default FileUpload;
