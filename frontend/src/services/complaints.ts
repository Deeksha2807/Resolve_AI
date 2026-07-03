import api from './api';

export interface Complaint {
  id: string;
  customer_id: string;
  assigned_technician_id: string | null;
  title: string;
  description: string;
  status: string;
  created_at: string;
  
  // AI Fields
  category: string | null;
  predicted_category: string | null;
  confidence_score: number | null;
  needs_review: boolean;
  
  // AI Metadata
  ai_model: string | null;
  ai_provider: string | null;
  ai_processing_time: number | null;
  ai_processed_at: string | null;
  
  summary: string | null;
  sentiment: string | null;
  urgency_score: number | null;
  predicted_priority: string | null;
  priority_score: number | null;
  predicted_resolution_time: number | null;
}

export interface ComplaintCreate {
  title: string;
  description: string;
}

export const complaintsService = {
  getComplaints: async (): Promise<Complaint[]> => {
    const response = await api.get<Complaint[]>('/complaints/');
    return response.data;
  },

  createComplaint: async (data: ComplaintCreate): Promise<Complaint> => {
    const response = await api.post<Complaint>('/complaints/', data);
    return response.data;
  },

  overrideCategory: async (id: string, category: string): Promise<Complaint> => {
    const response = await api.patch<Complaint>(`/complaints/${id}/category`, { category });
    return response.data;
  },

  getDuplicates: async (id: string): Promise<{ duplicates: any[] }> => {
    const response = await api.get<{ duplicates: any[] }>(`/complaints/${id}/duplicates`);
    return response.data;
  },

  getRecommendations: async (id: string): Promise<{ recommendations: any[] }> => {
    const response = await api.get<{ recommendations: any[] }>(`/complaints/${id}/recommendations`);
    return response.data;
  },

  assignTechnician: async (id: string, technician_id: string): Promise<Complaint> => {
    const response = await api.post<Complaint>(`/complaints/${id}/assign`, { technician_id });
    return response.data;
  },
};
