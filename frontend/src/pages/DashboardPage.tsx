import { Typography, Grid, Card, CardContent } from '@mui/material';
import PageHeader from '../components/layout/PageHeader';
import { useDeliveryList } from '../hooks/useDeliveries';

export default function DashboardPage() {
  const { data, total, loading } = useDeliveryList({ page: 1, limit: 100 });

  const pendingCount = data.filter((d) => d.status === 'pending').length;
  const inTransitCount = data.filter((d) => d.status === 'in_transit').length;
  const outForDeliveryCount = data.filter((d) => d.status === 'out_for_delivery').length;
  const deliveredCount = data.filter((d) => d.status === 'delivered').length;
  const failedCount = data.filter((d) => d.status === 'failed').length;

  const stats = [
    { label: 'Total Deliveries', value: total, color: '#2e7d32' },
    { label: 'Pending', value: pendingCount, color: '#ed6c02' },
    { label: 'In Transit', value: inTransitCount, color: '#0288d1' },
    { label: 'Out for Delivery', value: outForDeliveryCount, color: '#7b1fa2' },
    { label: 'Delivered', value: deliveredCount, color: '#2e7d32' },
    { label: 'Failed', value: failedCount, color: '#d32f2f' },
  ];

  return (
    <>
      <PageHeader title="Dashboard" />
      <Grid container spacing={3}>
        {stats.map((stat) => (
          <Grid item xs={12} sm={6} md={4} lg={2} key={stat.label}>
            <Card>
              <CardContent>
                <Typography variant="subtitle2" color="text.secondary">
                  {stat.label}
                </Typography>
                <Typography variant="h4" sx={{ color: stat.color, mt: 1 }}>
                  {loading ? '...' : stat.value}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </>
  );
}
