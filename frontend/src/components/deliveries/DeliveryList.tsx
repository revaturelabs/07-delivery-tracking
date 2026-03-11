import {
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  IconButton,
  Tooltip,
  Typography,
  Skeleton,
  TablePagination,
} from '@mui/material';
import VisibilityIcon from '@mui/icons-material/Visibility';
import { useNavigate } from 'react-router-dom';
import { Delivery } from '../../types/delivery.types';
import StatusChip from '../common/StatusChip';
import ErrorAlert from '../common/ErrorAlert';
import { formatDate } from '../../utils/formatters';

interface DeliveryListProps {
  data: Delivery[];
  total: number;
  page: number;
  limit: number;
  loading: boolean;
  error: string | null;
  onPageChange: (page: number) => void;
  onLimitChange: (limit: number) => void;
}

export default function DeliveryList({
  data,
  total,
  page,
  limit,
  loading,
  error,
  onPageChange,
  onLimitChange,
}: DeliveryListProps) {
  const navigate = useNavigate();

  if (error) return <ErrorAlert message={error} />;

  return (
    <Paper>
      <TableContainer>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Tracking #</TableCell>
              <TableCell>Receiver</TableCell>
              <TableCell>Receiver Phone</TableCell>
              <TableCell>Driver</TableCell>
              <TableCell>Status</TableCell>
              <TableCell>Est. Delivery</TableCell>
              <TableCell>Created</TableCell>
              <TableCell>Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {loading
              ? Array.from({ length: 5 }).map((_, i) => (
                  <TableRow key={i}>
                    {Array.from({ length: 8 }).map((_, j) => (
                      <TableCell key={j}>
                        <Skeleton />
                      </TableCell>
                    ))}
                  </TableRow>
                ))
              : data.length === 0 ? (
                  <TableRow>
                    <TableCell colSpan={8} align="center">
                      <Typography color="text.secondary" sx={{ py: 3 }}>
                        No records found
                      </Typography>
                    </TableCell>
                  </TableRow>
                ) : (
                  data.map((delivery) => (
                    <TableRow key={delivery._id} hover>
                      <TableCell>{delivery.tracking_number}</TableCell>
                      <TableCell>{delivery.receiver_name}</TableCell>
                      <TableCell>{delivery.receiver_phone}</TableCell>
                      <TableCell>{delivery.assigned_driver || 'Unassigned'}</TableCell>
                      <TableCell>
                        <StatusChip status={delivery.status} />
                      </TableCell>
                      <TableCell>{delivery.estimated_delivery_date || '-'}</TableCell>
                      <TableCell>{formatDate(delivery.created_at)}</TableCell>
                      <TableCell>
                        <Tooltip title="View">
                          <IconButton
                            size="small"
                            onClick={() => navigate(`/deliveries/${delivery._id}`)}
                          >
                            <VisibilityIcon />
                          </IconButton>
                        </Tooltip>
                      </TableCell>
                    </TableRow>
                  ))
                )}
          </TableBody>
        </Table>
      </TableContainer>
      <TablePagination
        component="div"
        count={total}
        page={page - 1}
        onPageChange={(_, newPage) => onPageChange(newPage + 1)}
        rowsPerPage={limit}
        onRowsPerPageChange={(e) => onLimitChange(parseInt(e.target.value, 10))}
        rowsPerPageOptions={[5, 10, 25]}
      />
    </Paper>
  );
}
