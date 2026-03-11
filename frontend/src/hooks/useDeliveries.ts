import { useState, useEffect, useCallback } from 'react';
import { deliveriesApi } from '../api/deliveriesApi';
import { Delivery, DeliveryListParams, DeliveryCreatePayload, DeliveryUpdatePayload } from '../types/delivery.types';

export function useDeliveryList(params: DeliveryListParams) {
  const [data, setData] = useState<Delivery[]>([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetch = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await deliveriesApi.list(params);
      setData(res.data);
      setTotal(res.pagination.total);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch deliveries');
    } finally {
      setLoading(false);
    }
  }, [JSON.stringify(params)]);

  useEffect(() => {
    fetch();
  }, [fetch]);

  return { data, total, loading, error, refetch: fetch };
}

export function useDeliveryDetail(id: string | undefined) {
  const [data, setData] = useState<Delivery | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetch = useCallback(async () => {
    if (!id) return;
    setLoading(true);
    setError(null);
    try {
      const res = await deliveriesApi.getById(id);
      setData(res.data);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch delivery');
    } finally {
      setLoading(false);
    }
  }, [id]);

  useEffect(() => {
    fetch();
  }, [fetch]);

  return { data, loading, error, refetch: fetch };
}

export function useCreateDelivery() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const mutate = async (payload: DeliveryCreatePayload) => {
    setLoading(true);
    setError(null);
    setSuccess(false);
    try {
      await deliveriesApi.create(payload);
      setSuccess(true);
    } catch (err: any) {
      setError(err.message || 'Failed to create delivery');
    } finally {
      setLoading(false);
    }
  };

  return { mutate, loading, error, success };
}

export function useUpdateDelivery() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const mutate = async (id: string, payload: DeliveryUpdatePayload) => {
    setLoading(true);
    setError(null);
    setSuccess(false);
    try {
      await deliveriesApi.update(id, payload);
      setSuccess(true);
    } catch (err: any) {
      setError(err.message || 'Failed to update delivery');
    } finally {
      setLoading(false);
    }
  };

  return { mutate, loading, error, success };
}
