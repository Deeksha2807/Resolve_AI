import React, { useEffect, useState } from 'react';
import { complaintsService, Complaint } from '../services/complaints';
import { useAuth } from '../context/AuthContext';
import { Check, X, ShieldAlert, FileText, AlertCircle, RefreshCw, Send, CheckCircle2, Terminal } from 'lucide-react';

export const ComplaintList: React.FC = () => {
  const { user } = useAuth();
  const [complaints, setComplaints] = useState<Complaint[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [overridingId, setOverridingId] = useState<string | null>(null);
  const [recommendationsFor, setRecommendationsFor] = useState<string | null>(null);
  const [recommendations, setRecommendations] = useState<any[]>([]);

  const handleFetchRecommendations = async (id: string) => {
    if (recommendationsFor === id) {
      setRecommendationsFor(null);
      setRecommendations([]);
      return;
    }
    const res = await complaintsService.getRecommendations(id);
    setRecommendations(res.recommendations);
    setRecommendationsFor(id);
  };

  const handleAssign = async (id: string, technicianId: string) => {
    await complaintsService.assignTechnician(id, technicianId);
    setRecommendationsFor(null);
    fetchComplaints();
  };

  const fetchComplaints = async () => {
    try {
      setLoading(true);
      const data = await complaintsService.getComplaints();
      setComplaints(data);
      setError(null);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to load complaints');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchComplaints();
  }, []);

  const handleOverride = async (id: string, newCategory: string) => {
    try {
      await complaintsService.overrideCategory(id, newCategory);
      await fetchComplaints();
    } catch (err) {
      alert('Failed to override category');
    }
  };

  const handleAcceptAI = async (id: string, predictedCategory: string) => {
    try {
      await complaintsService.overrideCategory(id, predictedCategory);
      await fetchComplaints();
    } catch (err) {
      alert('Failed to accept AI category');
    }
  };

  if (loading) {
    return (
      <div className="p-6 text-center text-slate-400 flex items-center justify-center gap-2">
        <RefreshCw className="w-5 h-5 animate-spin" />
        <span>Loading complaints...</span>
      </div>
    );
  }

  if (error) {
    return (
      <div className="p-6 text-red-400 bg-red-950/20 rounded-xl border border-red-900/50 flex items-center gap-2">
        <ShieldAlert className="w-5 h-5" />
        <span>{error}</span>
      </div>
    );
  }

  if (complaints.length === 0) {
    return (
      <div className="p-8 text-center text-slate-500 bg-slate-900 rounded-xl border border-slate-800">
        <FileText className="w-8 h-8 mx-auto mb-3 opacity-50" />
        <p>No complaints found.</p>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      <div className="flex justify-between items-center mb-4">
        <h3 className="text-lg font-bold text-slate-200">Active Complaints</h3>
        <button 
          onClick={fetchComplaints}
          className="text-xs text-brand-400 flex items-center gap-1 hover:text-brand-300"
        >
          <RefreshCw className="w-3 h-3" /> Refresh
        </button>
      </div>

      {complaints.map((c) => (
        <div key={c.id} className="p-5 rounded-xl bg-slate-900 border border-slate-800 space-y-4 hover:border-slate-700 transition-colors">
          <div className="flex justify-between items-start">
            <div>
              <h4 className="font-semibold text-slate-100">{c.title}</h4>
              <p className="text-sm text-slate-400 mt-1">{c.description}</p>
              
              {c.summary && (
                <div className="mt-3 p-3 bg-slate-800/50 rounded-lg border border-slate-700/50 flex flex-col gap-2">
                  <div className="flex gap-2 items-start">
                    <div className="text-brand-400 mt-0.5">
                      <FileText className="w-4 h-4" />
                    </div>
                    <div>
                      <span className="text-[10px] font-bold uppercase tracking-widest text-brand-400 block mb-1">AI Generated Summary</span>
                      <p className="text-sm text-slate-300 leading-relaxed">{c.summary}</p>
                    </div>
                  </div>
                  
                  {/* AI Insights: Sentiment & Urgency */}
                  {(c.sentiment && c.urgency_score !== undefined) || c.predicted_priority ? (
                    <div className="mt-2 pt-2 border-t border-slate-700/50 flex flex-col gap-2">
                      <div className="flex flex-wrap gap-4 text-xs">
                        {c.sentiment && (
                          <div>
                            <span className="text-slate-500 font-semibold mr-1">Sentiment:</span>
                            <span className={`font-medium ${c.sentiment === 'Negative' ? 'text-red-400' : c.sentiment === 'Positive' ? 'text-emerald-400' : 'text-amber-400'}`}>
                              {c.sentiment === 'Negative' ? '🔴' : c.sentiment === 'Positive' ? '🟢' : '🟡'} {c.sentiment}
                            </span>
                          </div>
                        )}
                        {c.urgency_score !== undefined && (
                          <div>
                            <span className="text-slate-500 font-semibold mr-1">Urgency:</span>
                            <span className={`font-medium ${c.urgency_score > 80 ? 'text-red-500 font-bold' : c.urgency_score > 60 ? 'text-amber-500' : 'text-slate-300'}`}>
                              {c.urgency_score}/100
                            </span>
                          </div>
                        )}
                        {c.predicted_priority && (
                          <div>
                            <span className="text-slate-500 font-semibold mr-1">Priority:</span>
                            <span className={`font-medium px-1.5 py-0.5 rounded ${c.predicted_priority.includes('P1') ? 'bg-red-500/20 text-red-400 font-bold' : c.predicted_priority.includes('P2') ? 'bg-amber-500/20 text-amber-400' : 'bg-slate-700/50 text-slate-300'}`}>
                              {c.predicted_priority}
                            </span>
                          </div>
                        )}
                      </div>
                      
                      {c.priority_reason && (
                        <div className="text-xs mt-1">
                          <span className="text-slate-500 font-semibold mr-1">Reasoning:</span>
                          <span className="text-slate-400 italic">{c.priority_reason}</span>
                        </div>
                      )}
                      
                      {/* Resolution Estimate */}
                      {c.predicted_resolution_time && (
                        <div className="mt-2 pt-2 border-t border-slate-700/30">
                          <div className="flex flex-wrap gap-4 text-xs mb-1">
                            <div>
                              <span className="text-slate-500 font-semibold mr-1">Estimated Resolution:</span>
                              <span className="text-brand-300 font-medium">{c.predicted_resolution_time} Hours</span>
                            </div>
                            {c.predicted_completion_time && (
                              <div>
                                <span className="text-slate-500 font-semibold mr-1">Expected Completion:</span>
                                <span className="text-slate-300">{new Date(c.predicted_completion_time).toLocaleString()}</span>
                              </div>
                            )}
                            {c.resolution_confidence && (
                              <div>
                                <span className="text-slate-500 font-semibold mr-1">Confidence:</span>
                                <span className="text-slate-300">{(c.resolution_confidence * 100).toFixed(0)}%</span>
                              </div>
                            )}
                          </div>
                          {c.resolution_reason && (
                            <div className="text-xs text-slate-400 italic">
                              <span className="text-slate-500 font-semibold mr-1 not-italic">ETA Reason:</span>
                              {c.resolution_reason}
                            </div>
                          )}
                        </div>
                      )}
                    </div>
                  ) : null}
                </div>
              )}
            </div>
            <div className="text-right flex flex-col items-end gap-1">
              <span className="text-xs font-mono text-slate-500">{new Date(c.created_at).toLocaleDateString()}</span>
              <span className={`text-xs px-2 py-0.5 rounded-full ${c.status === 'open' ? 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/20' : 'bg-slate-800 text-slate-400 border border-slate-700'}`}>
                {c.status.toUpperCase()}
              </span>
            </div>
          </div>

          {/* AI Metadata Section */}
          <div className="mt-4 p-4 rounded-lg bg-slate-950/50 border border-brand-500/10 relative overflow-hidden">
            <div className="absolute top-0 left-0 w-1 h-full bg-gradient-to-b from-brand-400 to-indigo-500"></div>
            
            <div className="flex items-start justify-between">
              <div>
                <h5 className="text-xs font-semibold text-brand-400 uppercase tracking-wider mb-2 flex items-center gap-1.5">
                  <Terminal className="w-3.5 h-3.5" /> AI Recommendation
                </h5>
                
                <div className="grid grid-cols-2 gap-x-8 gap-y-2 text-sm">
                  <div>
                    <span className="text-slate-500 text-xs">Prediction:</span>
                    <span className="ml-2 font-medium text-slate-200">
                      {c.predicted_category || 'Processing...'}
                    </span>
                  </div>
                  <div>
                    <span className="text-slate-500 text-xs">Confidence:</span>
                    <span className="ml-2 font-medium text-slate-200">
                      {c.confidence_score ? `${(c.confidence_score * 100).toFixed(1)}%` : 'N/A'}
                    </span>
                  </div>
                  <div>
                    <span className="text-slate-500 text-xs">Current Category:</span>
                    <span className="ml-2 font-medium text-emerald-400">
                      {c.category || 'Not Set'}
                    </span>
                  </div>
                </div>
              </div>

              {/* Admin Actions */}
              {user?.role === 'admin' && (
                <div className="flex flex-col gap-2">
                  {c.needs_review && (
                    <div className="flex items-center gap-1.5 text-amber-400 text-xs font-semibold bg-amber-400/10 px-2 py-1 rounded">
                      <AlertCircle className="w-3.5 h-3.5" />
                      Needs Review
                    </div>
                  )}
                  
                  {(!c.category || c.category !== c.predicted_category) && c.predicted_category !== 'Other' && (
                    <button
                      onClick={() => handleAcceptAI(c.id, c.predicted_category!)}
                      className="text-xs flex items-center justify-center gap-1 px-3 py-1.5 bg-emerald-500/10 hover:bg-emerald-500/20 text-emerald-400 rounded-md border border-emerald-500/20 transition-colors"
                    >
                      <CheckCircle2 className="w-3.5 h-3.5" /> Accept AI
                    </button>
                  )}
                  
                  <div className="relative group">
                    <select
                      className="text-xs bg-slate-900 border border-slate-700 text-slate-300 rounded-md px-2 py-1.5 appearance-none pr-6 w-32 cursor-pointer hover:border-slate-600 focus:outline-none focus:border-brand-500"
                      value={c.category || ''}
                      onChange={(e) => handleOverride(c.id, e.target.value)}
                    >
                      <option value="" disabled>Override...</option>
                      {['Network', 'Electrical', 'Plumbing', 'Infrastructure', 'Software', 'Hardware', 'Security', 'Cleaning', 'Other'].map(cat => (
                        <option key={cat} value={cat}>{cat}</option>
                      ))}
                    </select>
                  </div>
                  <button 
                    onClick={async () => {
                      const res = await complaintsService.getDuplicates(c.id);
                      if (res.duplicates.length > 0) {
                        alert(`Found ${res.duplicates.length} duplicate(s)!\n` + res.duplicates.map((d: any) => `- ${d.title} (${(d.similarity*100).toFixed(0)}%)`).join('\n'));
                      } else {
                        alert("No semantic duplicates found.");
                      }
                    }}
                    className="text-xs text-slate-400 hover:text-slate-200 mt-1"
                  >
                    Check Duplicates
                  </button>

                  <button
                    onClick={() => handleFetchRecommendations(c.id)}
                    className="text-xs flex items-center justify-center gap-1 px-3 py-1.5 bg-brand-500/10 hover:bg-brand-500/20 text-brand-400 rounded-md border border-brand-500/20 transition-colors mt-2"
                  >
                    <Terminal className="w-3.5 h-3.5" /> {recommendationsFor === c.id ? 'Close AI Recommendations' : 'AI Recommendations'}
                  </button>
                </div>
              )}
            </div>

            {/* AI Recommendations Panel */}
            {recommendationsFor === c.id && (
              <div className="mt-4 pt-4 border-t border-slate-700/50">
                <h5 className="text-xs font-bold uppercase tracking-widest text-slate-400 mb-3">AI Technician Recommendations</h5>
                {recommendations.length === 0 ? (
                  <p className="text-sm text-slate-500 italic">No available technicians found.</p>
                ) : (
                  <div className="space-y-3">
                    {recommendations.map((rec, idx) => (
                      <div key={rec.technician_id} className="p-3 bg-slate-800/30 border border-slate-700 rounded-lg flex justify-between items-start">
                        <div>
                          <div className="flex items-center gap-2">
                            <span className="text-slate-200 font-semibold">{idx + 1}. {rec.name}</span>
                            <span className="text-xs font-mono text-brand-400 bg-brand-400/10 px-1.5 py-0.5 rounded">Score: {rec.score.toFixed(0)}</span>
                          </div>
                          <p className="text-xs text-slate-400 mt-1 italic leading-relaxed">{rec.reason}</p>
                        </div>
                        <button 
                          onClick={() => handleAssign(c.id, rec.technician_id)}
                          className="text-xs bg-brand-600 hover:bg-brand-500 text-white px-3 py-1.5 rounded-md font-semibold transition-colors"
                        >
                          Assign
                        </button>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}
            
            {/* Extended Metadata */}
            <div className="mt-3 pt-3 border-t border-slate-800/50 flex gap-4 text-[10px] text-slate-500 font-mono">
              <span title="Provider">PROV: {c.ai_provider || 'N/A'}</span>
              <span title="Model">MOD: {c.ai_model || 'N/A'}</span>
              <span title="Process Time">TIME: {c.ai_processing_time ? `${c.ai_processing_time.toFixed(2)}s` : 'N/A'}</span>
            </div>
          </div>
        </div>
      ))}
    </div>
  );
};
