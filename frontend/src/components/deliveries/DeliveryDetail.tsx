import { Box, Typography, Paper, Grid, Divider, Skeleton } from '@mui/material';
import { Delivery } from '../../types/delivery.types';
import StatusChip from '../common/StatusChip';
import ErrorAlert from '../common/ErrorAlert';
import { formatDate } from '../../utils/formatters';

interface DeliveryDetailProps {
  data: Delivery | null;
  loading: boolean;
  error: string | null;
}

export default function DeliveryDetail({ data, loading, error }: DeliveryDetailProps) {
  if (error) return <ErrorAlert message={error} />;
  if (loading) {
    return (
      <Paper sx={{ p: 3 }}>
        {Array.from({ length: 8 }).map((_, i) => (
          <Skeleton key={i} height={40} sx={{ mb: 1 }} />
        ))}
      </Paper>
    );
  }
  if (!data) return null;

  return (
    <Paper sx={{ p: 3 }}>
      <Typography variant="h6" gutterBottom>
        {data.tracking_number}
      </Typography>
      <Divider sx={{ mb: 2 }} />
      <Grid container spacing={2}>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Status
          </Typography>
          <StatusChip status={data.status} />
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Assigned Driver
          </Typography>
          <Typography>{data.assigned_driver || 'Unassigned'}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Est. Delivery Date
          </Typography>
          <Typography>{data.estimated_delivery_date || '-'}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Created By
          </Typography>
          <Typography>{data.created_by_name}</Typography>
        </Grid>

        <Grid item xs={12}>
          <Divider sx={{ my: 1 }} />
        </Grid>

        <Grid item xs={12} sm={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Sender Name
          </Typography>
          <Typography>{data.sender_name}</Typography>
        </Grid>
        <Grid item xs={12} sm={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Sender Address
          </Typography>
          <Typography>{data.sender_address}</Typography>
        </Grid>

        <Grid item xs={12} sm={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Receiver Name
          </Typography>
          <Typography>{data.receiver_name}</Typography>
        </Grid>
        <Grid item xs={12} sm={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Receiver Address
          </Typography>
          <Typography>{data.receiver_address}</Typography>
        </Grid>
        <Grid item xs={12} sm={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Receiver Phone
          </Typography>
          <Typography>{data.receiver_phone}</Typography>
        </Grid>

        <Grid item xs={12}>
          <Typography variant="subtitle2" color="text.secondary">
            Package Description
          </Typography>
          <Typography sx={{ whiteSpace: 'pre-wrap' }}>{data.package_description}</Typography>
        </Grid>

        <Grid item xs={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Created At
          </Typography>
          <Typography>{formatDate(data.created_at)}</Typography>
        </Grid>
        <Grid item xs={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Updated At
          </Typography>
          <Typography>{formatDate(data.updated_at)}</Typography>
        </Grid>
      </Grid>
    </Paper>
  );
}
