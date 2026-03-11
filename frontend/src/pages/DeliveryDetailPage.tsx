import { useParams } from 'react-router-dom';
import PageHeader from '../components/layout/PageHeader';
import DeliveryDetail from '../components/deliveries/DeliveryDetail';
import { useDeliveryDetail } from '../hooks/useDeliveries';

export default function DeliveryDetailPage() {
  const { id } = useParams<{ id: string }>();
  const { data, loading, error } = useDeliveryDetail(id);

  return (
    <>
      <PageHeader title="Delivery Details" />
      <DeliveryDetail data={data} loading={loading} error={error} />
    </>
  );
}
