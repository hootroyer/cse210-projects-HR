import React from 'react';
import { Container, Typography } from '@mui/material';

function PropertiesPage() {
  return (
    <Container maxWidth="lg" sx={{ mt: 4 }}>
      <Typography variant="h3" gutterBottom>
        Properties
      </Typography>
      <Typography>
        Browse all auction properties - Coming soon!
      </Typography>
    </Container>
  );
}

export default PropertiesPage;
