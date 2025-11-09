import React from 'react';
import { Container, Typography } from '@mui/material';

function DashboardPage() {
  return (
    <Container maxWidth="lg" sx={{ mt: 4 }}>
      <Typography variant="h3" gutterBottom>
        Dashboard
      </Typography>
      <Typography>
        Your personalized dashboard - Coming soon!
      </Typography>
    </Container>
  );
}

export default DashboardPage;
