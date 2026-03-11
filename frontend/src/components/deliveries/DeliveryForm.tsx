import { useForm, Controller } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import {
  Box,
  TextField,
  Button,
  CircularProgress,
  Alert,
} from '@mui/material';

const deliverySchema = z.object({
  sender_name: z.string().min(1, 'Sender name is required').max(200),
  sender_address: z.string().min(1, 'Sender address is required').max(500),
  receiver_name: z.string().min(1, 'Receiver name is required').max(200),
  receiver_address: z.string().min(1, 'Receiver address is required').max(500),
  receiver_phone: z.string().min(1, 'Receiver phone is required').max(20),
  package_description: z.string().min(1, 'Package description is required').max(2000),
  assigned_driver: z.string().optional(),
  estimated_delivery_date: z.string().optional(),
});

type DeliveryFormData = z.infer<typeof deliverySchema>;

interface DeliveryFormProps {
  onSubmit: (data: DeliveryFormData) => Promise<void>;
  loading: boolean;
  error: string | null;
}

export default function DeliveryForm({ onSubmit, loading, error }: DeliveryFormProps) {
  const {
    control,
    handleSubmit,
    formState: { errors },
  } = useForm<DeliveryFormData>({
    resolver: zodResolver(deliverySchema),
    defaultValues: {
      sender_name: '',
      sender_address: '',
      receiver_name: '',
      receiver_address: '',
      receiver_phone: '',
      package_description: '',
      assigned_driver: '',
      estimated_delivery_date: '',
    },
  });

  return (
    <Box component="form" onSubmit={handleSubmit(onSubmit)} sx={{ maxWidth: 600 }}>
      {error && (
        <Alert severity="error" sx={{ mb: 2 }}>
          {error}
        </Alert>
      )}

      <Controller
        name="sender_name"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Sender Name"
            fullWidth
            margin="normal"
            error={!!errors.sender_name}
            helperText={errors.sender_name?.message}
          />
        )}
      />

      <Controller
        name="sender_address"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Sender Address"
            fullWidth
            multiline
            rows={2}
            margin="normal"
            error={!!errors.sender_address}
            helperText={errors.sender_address?.message}
          />
        )}
      />

      <Controller
        name="receiver_name"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Receiver Name"
            fullWidth
            margin="normal"
            error={!!errors.receiver_name}
            helperText={errors.receiver_name?.message}
          />
        )}
      />

      <Controller
        name="receiver_address"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Receiver Address"
            fullWidth
            multiline
            rows={2}
            margin="normal"
            error={!!errors.receiver_address}
            helperText={errors.receiver_address?.message}
          />
        )}
      />

      <Controller
        name="receiver_phone"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Receiver Phone"
            fullWidth
            margin="normal"
            error={!!errors.receiver_phone}
            helperText={errors.receiver_phone?.message}
          />
        )}
      />

      <Controller
        name="package_description"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Package Description"
            fullWidth
            multiline
            rows={3}
            margin="normal"
            error={!!errors.package_description}
            helperText={errors.package_description?.message}
          />
        )}
      />

      <Controller
        name="assigned_driver"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Assigned Driver (optional)"
            fullWidth
            margin="normal"
          />
        )}
      />

      <Controller
        name="estimated_delivery_date"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Estimated Delivery Date"
            type="date"
            fullWidth
            margin="normal"
            InputLabelProps={{ shrink: true }}
          />
        )}
      />

      <Button
        type="submit"
        variant="contained"
        sx={{ mt: 2 }}
        disabled={loading}
        startIcon={loading ? <CircularProgress size={20} /> : null}
      >
        {loading ? 'Creating...' : 'Create Delivery'}
      </Button>
    </Box>
  );
}
