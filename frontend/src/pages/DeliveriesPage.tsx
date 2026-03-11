import { useState } from 'react';
import {
  Box,
  TextField,
  MenuItem,
  InputAdornment,
} from '@mui/material';
import SearchIcon from '@mui/icons-material/Search';
import PageHeader from '../components/layout/PageHeader';
import DeliveryList from '../components/deliveries/DeliveryList';
import { useDeliveryList } from '../hooks/useDeliveries';
import { DELIVERY_STATUSES } from '../utils/constants';

export default function DeliveriesPage() {
  const [page, setPage] = useState(1);
  const [limit, setLimit] = useState(10);
  const [status, setStatus] = useState('');
  const [search, setSearch] = useState('');

  const { data, total, loading, error } = useDeliveryList({
    page,
    limit,
    status: status || undefined,
    search: search || undefined,
  });

  return (
    <>
      <PageHeader title="Deliveries" actionLabel="New Delivery" actionPath="/deliveries/new" />
      <Box sx={{ display: 'flex', gap: 2, mb: 2, flexWrap: 'wrap' }}>
        <TextField
          size="small"
          placeholder="Search by tracking #, receiver..."
          value={search}
          onChange={(e) => { setSearch(e.target.value); setPage(1); }}
          InputProps={{
            startAdornment: (
              <InputAdornment position="start">
                <SearchIcon />
              </InputAdornment>
            ),
          }}
          sx={{ minWidth: 280 }}
        />
        <TextField
          select
          size="small"
          label="Status"
          value={status}
          onChange={(e) => { setStatus(e.target.value); setPage(1); }}
          sx={{ minWidth: 180 }}
        >
          <MenuItem value="">All</MenuItem>
          {DELIVERY_STATUSES.map((s) => (
            <MenuItem key={s.value} value={s.value}>
              {s.label}
            </MenuItem>
          ))}
        </TextField>
      </Box>
      <DeliveryList
        data={data}
        total={total}
        page={page}
        limit={limit}
        loading={loading}
        error={error}
        onPageChange={setPage}
        onLimitChange={(l) => { setLimit(l); setPage(1); }}
      />
    </>
  );
}
