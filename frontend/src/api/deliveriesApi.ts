import axiosInstance from './axiosInstance';
import { DeliveryCreatePayload, DeliveryUpdatePayload, DeliveryListParams } from '../types/delivery.types';

export const deliveriesApi = {
  create: async (payload: DeliveryCreatePayload) => {
    const response = await axiosInstance.post('/api/v1/deliveries', payload);
    return response.data;
  },

  list: async (params: DeliveryListParams) => {
    const response = await axiosInstance.get('/api/v1/deliveries', { params });
    return response.data;
  },

  getById: async (id: string) => {
    const response = await axiosInstance.get(`/api/v1/deliveries/${id}`);
    return response.data;
  },

  update: async (id: string, payload: DeliveryUpdatePayload) => {
    const response = await axiosInstance.put(`/api/v1/deliveries/${id}`, payload);
    return response.data;
  },
};
