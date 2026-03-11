export interface Delivery {
  _id: string;
  tracking_number: string;
  sender_name: string;
  sender_address: string;
  receiver_name: string;
  receiver_address: string;
  receiver_phone: string;
  package_description: string;
  assigned_driver: string | null;
  estimated_delivery_date: string | null;
  status: string;
  created_by: string;
  created_by_name: string;
  version: number;
  created_at: string;
  updated_at: string;
}

export interface DeliveryCreatePayload {
  sender_name: string;
  sender_address: string;
  receiver_name: string;
  receiver_address: string;
  receiver_phone: string;
  package_description: string;
  assigned_driver?: string;
  estimated_delivery_date?: string;
}

export interface DeliveryUpdatePayload {
  sender_name?: string;
  sender_address?: string;
  receiver_name?: string;
  receiver_address?: string;
  receiver_phone?: string;
  package_description?: string;
  assigned_driver?: string;
  estimated_delivery_date?: string;
  status?: string;
  version: number;
}

export interface DeliveryListParams {
  page?: number;
  limit?: number;
  status?: string;
  assigned_driver?: string;
  date_from?: string;
  date_to?: string;
  search?: string;
}

export interface PaginatedResponse<T> {
  success: boolean;
  data: T[];
  pagination: {
    total: number;
    page: number;
    limit: number;
  };
}

export interface ApiResponse<T> {
  success: boolean;
  data: T;
  message: string;
}
