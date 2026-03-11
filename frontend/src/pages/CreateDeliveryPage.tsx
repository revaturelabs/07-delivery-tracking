import { useNavigate } from 'react-router-dom';
import { Snackbar, Alert } from '@mui/material';
import PageHeader from '../components/layout/PageHeader';
import DeliveryForm from '../components/deliveries/DeliveryForm';
import { useCreateDelivery } from '../hooks/useDeliveries';

export default function CreateDeliveryPage() {
  const navigate = useNavigate();
  const { mutate, loading, error, success } = useCreateDelivery();

  const handleSubmit = async (data: any) => {
    await mutate(data);
  };

  return (
    <>
      <PageHeader title="Create Delivery" />
      <DeliveryForm onSubmit={handleSubmit} loading={loading} error={error} />
      <Snackbar
        open={success}
        autoHideDuration={2000}
        onClose={() => navigate('/deliveries')}
      >
        <Alert severity="success" variant="filled">
          Delivery created successfully!
        </Alert>
      </Snackbar>
    </>
  );
}
