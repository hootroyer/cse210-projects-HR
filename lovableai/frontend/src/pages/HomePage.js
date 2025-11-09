import React from 'react';
import { Link } from 'react-router-dom';
import { Container, Typography, Button, Box, Grid, Card, CardContent } from '@mui/material';
import SearchIcon from '@mui/icons-material/Search';
import TrendingUpIcon from '@mui/icons-material/TrendingUp';
import PublicIcon from '@mui/icons-material/Public';

function HomePage() {
  return (
    <Box>
      {/* Hero Section */}
      <Box
        sx={{
          bgcolor: 'primary.main',
          color: 'white',
          py: 10,
          textAlign: 'center',
        }}
      >
        <Container maxWidth="md">
          <Typography variant="h2" component="h1" gutterBottom fontWeight="bold">
            Discover Global Auction Properties
          </Typography>
          <Typography variant="h5" paragraph>
            AI-powered platform to find the best real estate auction deals worldwide
          </Typography>
          <Box mt={4}>
            <Button
              component={Link}
              to="/register"
              variant="contained"
              size="large"
              sx={{ bgcolor: 'white', color: 'primary.main', mr: 2 }}
            >
              Start Free Trial
            </Button>
            <Button
              component={Link}
              to="/properties"
              variant="outlined"
              size="large"
              sx={{ borderColor: 'white', color: 'white' }}
            >
              View Properties
            </Button>
          </Box>
        </Container>
      </Box>

      {/* Features Section */}
      <Container maxWidth="lg" sx={{ py: 8 }}>
        <Typography variant="h3" align="center" gutterBottom fontWeight="bold">
          Why Choose LovableAI?
        </Typography>
        <Grid container spacing={4} mt={2}>
          <Grid item xs={12} md={4}>
            <Card elevation={2}>
              <CardContent sx={{ textAlign: 'center', py: 4 }}>
                <SearchIcon sx={{ fontSize: 60, color: 'primary.main', mb: 2 }} />
                <Typography variant="h5" gutterBottom fontWeight="bold">
                  Automated Discovery
                </Typography>
                <Typography color="text.secondary">
                  Our AI scans thousands of auction properties daily from sources worldwide
                </Typography>
              </CardContent>
            </Card>
          </Grid>
          <Grid item xs={12} md={4}>
            <Card elevation={2}>
              <CardContent sx={{ textAlign: 'center', py: 4 }}>
                <TrendingUpIcon sx={{ fontSize: 60, color: 'secondary.main', mb: 2 }} />
                <Typography variant="h5" gutterBottom fontWeight="bold">
                  Smart ROI Analysis
                </Typography>
                <Typography color="text.secondary">
                  Get personalized top 10 properties based on ROI, location, and risk factors
                </Typography>
              </CardContent>
            </Card>
          </Grid>
          <Grid item xs={12} md={4}>
            <Card elevation={2}>
              <CardContent sx={{ textAlign: 'center', py: 4 }}>
                <PublicIcon sx={{ fontSize: 60, color: 'primary.main', mb: 2 }} />
                <Typography variant="h5" gutterBottom fontWeight="bold">
                  Global Coverage
                </Typography>
                <Typography color="text.secondary">
                  Access properties from US, UK, Australia, and 50+ countries worldwide
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      </Container>

      {/* Pricing Section */}
      <Box sx={{ bgcolor: 'grey.100', py: 8 }}>
        <Container maxWidth="lg">
          <Typography variant="h3" align="center" gutterBottom fontWeight="bold">
            Simple Pricing
          </Typography>
          <Grid container spacing={4} mt={2}>
            <Grid item xs={12} md={4}>
              <Card>
                <CardContent sx={{ textAlign: 'center', py: 4 }}>
                  <Typography variant="h4" gutterBottom>
                    Free
                  </Typography>
                  <Typography variant="h3" color="primary" gutterBottom>
                    $0
                  </Typography>
                  <Typography paragraph>Top 10 properties weekly</Typography>
                  <Button variant="outlined" component={Link} to="/register">
                    Get Started
                  </Button>
                </CardContent>
              </Card>
            </Grid>
            <Grid item xs={12} md={4}>
              <Card elevation={4}>
                <CardContent sx={{ textAlign: 'center', py: 4 }}>
                  <Typography variant="h4" gutterBottom>
                    Basic
                  </Typography>
                  <Typography variant="h3" color="primary" gutterBottom>
                    $9/mo
                  </Typography>
                  <Typography paragraph>Top 50 properties daily</Typography>
                  <Button variant="contained" component={Link} to="/register">
                    Start Trial
                  </Button>
                </CardContent>
              </Card>
            </Grid>
            <Grid item xs={12} md={4}>
              <Card>
                <CardContent sx={{ textAlign: 'center', py: 4 }}>
                  <Typography variant="h4" gutterBottom>
                    Pro
                  </Typography>
                  <Typography variant="h3" color="primary" gutterBottom>
                    $49/mo
                  </Typography>
                  <Typography paragraph>Unlimited + ML predictions</Typography>
                  <Button variant="contained" component={Link} to="/register">
                    Start Trial
                  </Button>
                </CardContent>
              </Card>
            </Grid>
          </Grid>
        </Container>
      </Box>
    </Box>
  );
}

export default HomePage;
