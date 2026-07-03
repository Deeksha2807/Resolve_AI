import React, { useState } from 'react';
import { complaintsService, Complaint } from '../services/complaints';
import { Send, Loader2, AlertTriangle, ExternalLink, CheckCircle } from 'lucide-react';

export const CreateComplaintForm: React.FC<{ onSuccess: () => void }> = ({ onSuccess }) => {
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  
  // Duplicate Handling
  const [checkingDuplicates, setCheckingDuplicates] = useState(false);
  const [duplicates, setDuplicates] = useState<any[]>([]);
  const [submittedComplaintId, setSubmittedComplaintId] = useState<string | null>(null);

  const pollForDuplicates = async (id: string, attempts = 0) => {
    try {
      if (attempts > 6) {
        // Stop checking after ~3 seconds
        finishSubmission();
        return;
      }
      
      const { duplicates: foundDups } = await complaintsService.getDuplicates(id);
      if (foundDups && foundDups.length > 0) {
        setDuplicates(foundDups);
        setCheckingDuplicates(false);
      } else {
        setTimeout(() => pollForDuplicates(id, attempts + 1), 500);
      }
    } catch (e) {
      finishSubmission();
    }
  };

  const finishSubmission = () => {
    setTitle('');
    setDescription('');
    setDuplicates([]);
    setSubmittedComplaintId(null);
    setCheckingDuplicates(false);
    onSuccess();
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!title.trim() || !description.trim()) return;

    try {
      setLoading(true);
      setError(null);
      const newComp = await complaintsService.createComplaint({ title, description });
      setSubmittedComplaintId(newComp.id);
      setCheckingDuplicates(true);
      
      // Start polling for duplicates (pipeline runs in background)
      pollForDuplicates(newComp.id);
      
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to create complaint');
    } finally {
      setLoading(false);
    }
  };

  if (duplicates.length > 0) {
    return (
      <div className="p-6 rounded-2xl bg-amber-500/10 border border-amber-500/30 space-y-4 shadow-lg">
        <h3 className="text-lg font-bold text-amber-500 flex items-center gap-2">
          <AlertTriangle className="w-5 h-5" /> Possible Duplicates Found
        </h3>
        <p className="text-sm text-slate-300">
          Your complaint has been filed, but our AI detected similar existing complaints.
        </p>
        
        <div className="space-y-2 mt-4">
          {duplicates.map(dup => (
            <div key={dup.id} className="p-3 bg-slate-900 rounded-lg border border-slate-700 flex justify-between items-center">
              <div>
                <p className="font-semibold text-slate-200 text-sm">{dup.title}</p>
                <p className="text-xs text-slate-400 mt-1">Status: {dup.status} | Similarity: {(dup.similarity * 100).toFixed(0)}%</p>
              </div>
              <a href="#" className="text-brand-400 p-2 hover:bg-slate-800 rounded-md">
                <ExternalLink className="w-4 h-4" />
              </a>
            </div>
          ))}
        </div>
        
        <div className="flex gap-3 pt-4 border-t border-amber-500/20">
          <button 
            onClick={finishSubmission}
            className="flex-1 py-2 bg-amber-500/20 hover:bg-amber-500/30 text-amber-500 font-semibold rounded-lg text-sm transition-colors"
          >
            Keep Mine (Submit Anyway)
          </button>
        </div>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit} className="p-6 rounded-2xl bg-slate-900 border border-slate-800 space-y-4 shadow-lg shadow-black/20">
      <h3 className="text-lg font-bold text-slate-200">File New Complaint</h3>
      
      {error && (
        <div className="p-3 text-sm text-red-400 bg-red-950/20 border border-red-900/50 rounded-lg">
          {error}
        </div>
      )}

      <div className="space-y-3">
        <div>
          <label className="block text-xs font-semibold text-slate-400 mb-1">Title</label>
          <input
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            className="w-full bg-slate-950 border border-slate-800 text-slate-200 rounded-lg px-4 py-2 focus:outline-none focus:border-brand-500 transition-colors"
            placeholder="Brief summary of the issue..."
            required
            disabled={loading || checkingDuplicates}
          />
        </div>
        
        <div>
          <label className="block text-xs font-semibold text-slate-400 mb-1">Description</label>
          <textarea
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            className="w-full h-32 bg-slate-950 border border-slate-800 text-slate-200 rounded-lg px-4 py-2 focus:outline-none focus:border-brand-500 transition-colors resize-none"
            placeholder="Detailed description for the AI classifier..."
            required
            disabled={loading || checkingDuplicates}
          />
        </div>
      </div>

      <button
        type="submit"
        disabled={loading || checkingDuplicates || !title || !description}
        className="w-full py-2.5 bg-brand-600 hover:bg-brand-500 disabled:bg-slate-800 disabled:text-slate-500 text-white font-semibold rounded-lg flex items-center justify-center gap-2 transition-colors"
      >
        {(loading || checkingDuplicates) ? <Loader2 className="w-5 h-5 animate-spin" /> : <Send className="w-5 h-5" />}
        {loading ? 'Submitting...' : checkingDuplicates ? 'Analyzing semantic duplicates...' : 'Submit Complaint'}
      </button>
    </form>
  );
};
