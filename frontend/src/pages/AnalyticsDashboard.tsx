import React, { useEffect, useState } from 'react';
import { analyticsService } from '../services/analytics';
import { Activity, AlertTriangle, BarChart3, Clock, CheckCircle, ShieldAlert } from 'lucide-react';

export const AnalyticsDashboard: React.FC = () => {
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const res = await analyticsService.getOverview();
        setData(res);
      } catch (error) {
        console.error("Failed to fetch analytics", error);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  if (loading) {
    return <div className="p-8 text-center text-slate-400">Loading AI Analytics...</div>;
  }

  if (!data) {
    return <div className="p-8 text-center text-red-400">Failed to load analytics data.</div>;
  }

  const { kpis, category_distribution, priority_distribution, sentiment_distribution } = data;

  return (
    <div className="p-8 max-w-7xl mx-auto space-y-6">
      <div className="flex justify-between items-center mb-8">
        <div>
          <h1 className="text-3xl font-bold text-slate-100 flex items-center gap-3">
            <Activity className="w-8 h-8 text-brand-400" />
            AI Analytics Dashboard
          </h1>
          <p className="text-slate-400 mt-2">Real-time system health and AI performance metrics</p>
        </div>
      </div>

      {/* KPI Overview Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
        <div className="bg-slate-800 border border-slate-700 p-6 rounded-xl">
          <div className="text-slate-400 text-sm font-semibold mb-2">Total Complaints</div>
          <div className="text-4xl font-bold text-white">{kpis.total_complaints}</div>
        </div>
        <div className="bg-slate-800 border border-slate-700 p-6 rounded-xl">
          <div className="text-slate-400 text-sm font-semibold mb-2 flex items-center gap-2">
            <AlertTriangle className="w-4 h-4 text-amber-500" /> Open Issues
          </div>
          <div className="text-4xl font-bold text-amber-400">{kpis.open_complaints}</div>
        </div>
        <div className="bg-slate-800 border border-slate-700 p-6 rounded-xl">
          <div className="text-slate-400 text-sm font-semibold mb-2 flex items-center gap-2">
            <ShieldAlert className="w-4 h-4 text-red-500" /> Critical (P1)
          </div>
          <div className="text-4xl font-bold text-red-400">{kpis.critical_p1_count}</div>
        </div>
        <div className="bg-slate-800 border border-slate-700 p-6 rounded-xl">
          <div className="text-slate-400 text-sm font-semibold mb-2 flex items-center gap-2">
            <BarChart3 className="w-4 h-4 text-emerald-500" /> Avg Urgency
          </div>
          <div className="text-4xl font-bold text-emerald-400">{kpis.average_urgency}/100</div>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-8">
        {/* Category Distribution */}
        <div className="bg-slate-800 border border-slate-700 p-6 rounded-xl col-span-1">
          <h3 className="text-lg font-semibold text-slate-200 mb-4 border-b border-slate-700 pb-2">Category Distribution</h3>
          <div className="space-y-4">
            {category_distribution.map((item: any) => (
              <div key={item.category}>
                <div className="flex justify-between text-sm mb-1">
                  <span className="text-slate-300">{item.category}</span>
                  <span className="text-slate-400 font-mono">{item.count}</span>
                </div>
                <div className="w-full bg-slate-700 rounded-full h-2">
                  <div 
                    className="bg-brand-500 h-2 rounded-full" 
                    style={{ width: `${(item.count / Math.max(kpis.total_complaints, 1)) * 100}%` }}
                  ></div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Priority Distribution */}
        <div className="bg-slate-800 border border-slate-700 p-6 rounded-xl col-span-1">
          <h3 className="text-lg font-semibold text-slate-200 mb-4 border-b border-slate-700 pb-2">AI Priority Matrix</h3>
          <div className="space-y-4">
            {priority_distribution.map((item: any) => (
              <div key={item.priority}>
                <div className="flex justify-between text-sm mb-1">
                  <span className="text-slate-300">{item.priority}</span>
                  <span className="text-slate-400 font-mono">{item.count}</span>
                </div>
                <div className="w-full bg-slate-700 rounded-full h-2">
                  <div 
                    className={`h-2 rounded-full ${item.priority?.includes('P1') ? 'bg-red-500' : item.priority?.includes('P2') ? 'bg-amber-500' : 'bg-slate-400'}`} 
                    style={{ width: `${(item.count / Math.max(kpis.total_complaints, 1)) * 100}%` }}
                  ></div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Sentiment Distribution */}
        <div className="bg-slate-800 border border-slate-700 p-6 rounded-xl col-span-1">
          <h3 className="text-lg font-semibold text-slate-200 mb-4 border-b border-slate-700 pb-2">Customer Sentiment</h3>
          <div className="space-y-4">
            {sentiment_distribution.map((item: any) => (
              <div key={item.sentiment}>
                <div className="flex justify-between text-sm mb-1">
                  <span className="text-slate-300 flex items-center gap-1">
                    {item.sentiment === 'Negative' ? '🔴' : item.sentiment === 'Positive' ? '🟢' : '🟡'} {item.sentiment}
                  </span>
                  <span className="text-slate-400 font-mono">{item.count}</span>
                </div>
                <div className="w-full bg-slate-700 rounded-full h-2">
                  <div 
                    className={`h-2 rounded-full ${item.sentiment === 'Negative' ? 'bg-red-400' : item.sentiment === 'Positive' ? 'bg-emerald-400' : 'bg-amber-400'}`} 
                    style={{ width: `${(item.count / Math.max(kpis.total_complaints, 1)) * 100}%` }}
                  ></div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
      
      {/* Footer Metrics */}
      <div className="mt-8 p-4 bg-brand-900/30 border border-brand-500/20 rounded-lg flex items-center justify-between">
        <span className="text-brand-300 text-sm">System currently tracking {kpis.total_duplicates} semantic duplicate suggestions automatically identified by AI.</span>
      </div>
    </div>
  );
};
