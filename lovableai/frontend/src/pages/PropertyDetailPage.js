import React from 'react';
import { Container, Typography } from '@mui/material';
import { useParams } from 'react-router-dom';

function PropertyDetailPage() {
  const { id } = useParams();

  return (
    <Container maxWidth="lg" sx={{ mt: 4 }}>
      <Typography variant="h3" gutterBottom>
        Property Details
      </Typography>
      <Typography>
        Property ID: {id} - Coming soon!
      </Typography>
    </Container>
  );
}

export default PropertyDetailPage;
