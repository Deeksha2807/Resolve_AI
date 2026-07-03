import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import api from '../services/api';
import { User, LogOut, Terminal, ShieldAlert, KeyRound, Wrench, FileCode, CheckCircle, Database } from 'lucide-react';
import { ComplaintList } from '../components/ComplaintList';
import { CreateComplaintForm } from '../components/CreateComplaintForm';

export const DashboardPage: React.FC = () => {
  const { user, logout } = useAuth();
  const [apiResponse, setApiResponse] = useState<string | null>(null);
  const [apiError, setApiError] = useState<string | null>(null);
  const [isLoadingApi, setIsLoadingApi] = useState(false);
  
  // State to trigger ComplaintList refresh
  const [refreshKey, setRefreshKey] = useState(0);
  const triggerRefresh = () => setRefreshKey(prev => prev + 1);

  const testEndpoint = async (endpoint: string) => {
    setApiResponse(null);
    setApiError(null);
    setIsLoadingApi(true);
    try {
      const response = await api.get(`/users/${endpoint}`);
      setApiResponse(JSON.stringify(response.data, null, 2));
    } catch (err: any) {
      setApiError(err.response?.data?.detail || 'Network Request failed');
    } finally {
      setIsLoadingApi(false);
    }
  };

  if (!user) return null;

  return (
    <div className="min-h-screen w-screen bg-slate-950 text-slate-100 flex flex-col">
      {/* Top Header Navbar */}
      <header className="sticky top-0 bg-slate-900/60 border-b border-slate-800/80 backdrop-blur-xl z-20 px-6 py-4 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-brand-600 flex items-center justify-center font-bold text-lg text-white shadow-md shadow-brand-600/30">
            RA
          </div>
          <div>
            <h1 className="font-bold text-lg leading-tight">ResolveAI</h1>
            <span className="text-xs text-slate-500 font-medium">Complaint Management Engine</span>
          </div>
        </div>

        <div className="flex items-center gap-4">
          <div className="hidden md:flex flex-col items-end">
            <span className="text-sm font-semibold text-slate-200">{user.full_name}</span>
            <span className="text-xs text-slate-400 capitalize bg-slate-800 px-2 py-0.5 rounded-full border border-slate-700/50 mt-0.5">
              {user.role}
            </span>
          </div>
          <button
            onClick={logout}
            className="p-2.5 rounded-xl bg-slate-800 hover:bg-red-500/10 hover:text-red-400 border border-slate-700/50 hover:border-red-500/20 transition-all duration-200"
            title="Log Out"
          >
            <LogOut className="w-5 h-5" />
          </button>
        </div>
      </header>

      {/* Main Grid Content */}
      <main className="flex-1 max-w-7xl w-full mx-auto p-6 grid grid-cols-1 lg:grid-cols-3 gap-6">
        
        {/* Profile Card & Info */}
        <section className="lg:col-span-1 space-y-6">
          <div className="p-6 rounded-2xl bg-slate-900 border border-slate-800 flex flex-col items-center text-center space-y-4 shadow-lg shadow-black/20">
            <div className="w-20 h-20 rounded-full bg-brand-500/10 border border-brand-500/20 flex items-center justify-center text-3xl font-semibold text-brand-400 relative">
              {user.full_name.charAt(0).toUpperCase()}
              <div className="absolute bottom-0 right-0 w-5 h-5 rounded-full bg-emerald-500 border-4 border-slate-900" title="Active Connection"></div>
            </div>
            <div className="space-y-1">
              <h2 className="text-xl font-bold text-slate-200">{user.full_name}</h2>
              <p className="text-sm text-slate-400 font-mono">{user.email}</p>
            </div>
            
            <div className="w-full pt-4 border-t border-slate-800 space-y-3 text-left">
              <div className="flex items-center justify-between text-sm">
                <span className="text-slate-500">Security Group:</span>
                <span className="font-semibold text-brand-400 capitalize">{user.role}</span>
              </div>
              <div className="flex items-center justify-between text-sm">
                <span className="text-slate-500">Registered:</span>
                <span className="font-mono text-xs text-slate-300">
                  {new Date(user.created_at).toLocaleDateString(undefined, {
                    year: 'numeric',
                    month: 'short',
                    day: 'numeric'
                  })}
                </span>
              </div>
              <div className="flex items-center justify-between text-sm">
                <span className="text-slate-500">Database ID:</span>
                <span className="font-mono text-[10px] text-slate-500 truncate max-w-[150px]" title={user.id}>
                  {user.id}
                </span>
              </div>
            </div>
          </div>

          {/* Quick Info Box depending on Role */}
          <div className="p-6 rounded-2xl bg-gradient-to-br from-slate-900 to-slate-950 border border-slate-800/80 space-y-4">
            <h3 className="font-semibold text-slate-300 flex items-center gap-2">
              <Database className="w-5 h-5 text-brand-400" />
              Role Constraints
            </h3>
            
            {user.role === 'admin' && (
              <p className="text-xs text-slate-400 leading-relaxed">
                As an <strong>Administrator</strong>, you have full write privileges to system tables, dispatcher schedules, configuration modules, and logs.
              </p>
            )}
            {user.role === 'technician' && (
              <p className="text-xs text-slate-400 leading-relaxed">
                As a <strong>Technician</strong>, you have access to assignment dispatcher tools, status switches, schedules, and active tasks.
              </p>
            )}
            {user.role === 'user' && (
              <p className="text-xs text-slate-400 leading-relaxed">
                As a <strong>User (Customer)</strong>, you can file new complaints, view ticket resolutions, and query details about pending resolutions.
              </p>
            )}
          </div>
        </section>

        {/* Access testing lab & API test */}
        <section className="lg:col-span-2 space-y-6">
          
          {(user.role === 'user' || user.role === 'admin') && (
            <CreateComplaintForm onSuccess={triggerRefresh} />
          )}

          <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 shadow-lg shadow-black/20">
            <ComplaintList key={refreshKey} />
          </div>
          
        </section>
      </main>
    </div>
  );
};
export default DashboardPage;
