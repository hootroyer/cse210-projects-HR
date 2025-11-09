"""
Base Scraper Class
All property scrapers should inherit from this class
"""
import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Optional
import time
import logging
from abc import ABC, abstractmethod

from app.config.settings import settings

logger = logging.getLogger(__name__)


class BaseScraper(ABC):
    """
    Base class for all property scrapers

    Subclasses must implement:
    - scrape(): Main scraping method
    - parse_property(): Parse individual property from HTML/JSON
    - normalize_data(): Convert to standard format
    """

    def __init__(self, country: str):
        """
        Initialize scraper

        Args:
            country: ISO 2-letter country code (e.g., 'US', 'GB', 'AU')
        """
        self.country = country.upper()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': settings.SCRAPING_USER_AGENT
        })
        self.properties = []

    @abstractmethod
    def scrape(self) -> List[Dict]:
        """
        Main scraping method - must be implemented by subclasses

        Returns:
            List of property dictionaries
        """
        pass

    @abstractmethod
    def parse_property(self, element) -> Optional[Dict]:
        """
        Parse a single property element

        Args:
            element: HTML element or JSON object containing property data

        Returns:
            Dictionary with property data or None if parsing fails
        """
        pass

    def normalize_data(self, raw_data: Dict) -> Dict:
        """
        Normalize property data to standard format

        Args:
            raw_data: Raw property data from scraper

        Returns:
            Normalized property dictionary
        """
        # Calculate ROI and scores
        normalized = {
            'source': self.get_source_name(),
            'country': self.country,
            'title': raw_data.get('title'),
            'description': raw_data.get('description'),
            'property_type': raw_data.get('property_type'),
            'address': raw_data.get('address'),
            'city': raw_data.get('city'),
            'state_province': raw_data.get('state_province'),
            'postal_code': raw_data.get('postal_code'),
            'latitude': raw_data.get('latitude'),
            'longitude': raw_data.get('longitude'),
            'auction_price': raw_data.get('auction_price'),
            'estimated_value': raw_data.get('estimated_value'),
            'currency': raw_data.get('currency', 'USD'),
            'bedrooms': raw_data.get('bedrooms'),
            'bathrooms': raw_data.get('bathrooms'),
            'square_feet': raw_data.get('square_feet'),
            'lot_size': raw_data.get('lot_size'),
            'year_built': raw_data.get('year_built'),
            'auction_date': raw_data.get('auction_date'),
            'auction_status': raw_data.get('auction_status'),
            'auction_url': raw_data.get('auction_url'),
            'images': raw_data.get('images', []),
            'raw_data': raw_data
        }

        # Calculate metrics
        normalized.update(self.calculate_metrics(normalized))

        return normalized

    def calculate_metrics(self, property_data: Dict) -> Dict:
        """
        Calculate ROI, risk score, and overall score

        Args:
            property_data: Normalized property data

        Returns:
            Dictionary with calculated metrics
        """
        metrics = {
            'estimated_repair_cost': 0,
            'estimated_roi': 0,
            'risk_score': 50,  # Default medium risk
            'overall_score': 0
        }

        auction_price = property_data.get('auction_price')
        estimated_value = property_data.get('estimated_value')

        if auction_price and estimated_value:
            # Estimate repair cost (simple heuristic - 10% of auction price)
            repair_cost = auction_price * 0.10

            # Calculate ROI
            closing_costs = auction_price * 0.05
            total_investment = auction_price + repair_cost + closing_costs
            potential_profit = estimated_value - total_investment

            roi = (potential_profit / total_investment) * 100 if total_investment > 0 else 0

            metrics['estimated_repair_cost'] = repair_cost
            metrics['estimated_roi'] = round(roi, 2)

            # Calculate overall score (0-100)
            # Simple scoring: higher ROI = higher score
            score = min(100, max(0, roi))  # Clamp between 0-100
            metrics['overall_score'] = round(score, 2)

        return metrics

    @abstractmethod
    def get_source_name(self) -> str:
        """
        Get the name of the data source

        Returns:
            Source name (e.g., 'auction.com', 'rightmove')
        """
        pass

    def fetch_page(self, url: str, params: Optional[Dict] = None) -> Optional[str]:
        """
        Fetch a web page with rate limiting and error handling

        Args:
            url: URL to fetch
            params: Optional query parameters

        Returns:
            HTML content or None if request fails
        """
        try:
            # Rate limiting
            time.sleep(settings.SCRAPING_REQUEST_DELAY)

            response = self.session.get(url, params=params, timeout=30)
            response.raise_for_status()

            logger.info(f"Successfully fetched: {url}")
            return response.text

        except requests.RequestException as e:
            logger.error(f"Error fetching {url}: {e}")
            return None

    def parse_html(self, html: str) -> BeautifulSoup:
        """
        Parse HTML content

        Args:
            html: HTML string

        Returns:
            BeautifulSoup object
        """
        return BeautifulSoup(html, 'lxml')

    def save_to_database(self, properties: List[Dict]):
        """
        Save properties to database

        Args:
            properties: List of normalized property dictionaries
        """
        # TODO: Implement database save logic
        # This will use SQLAlchemy to insert/update properties
        logger.info(f"Would save {len(properties)} properties to database")
        pass

    def run(self) -> List[Dict]:
        """
        Run the scraper and return normalized properties

        Returns:
            List of normalized property dictionaries
        """
        logger.info(f"Starting {self.get_source_name()} scraper for {self.country}")

        try:
            # Scrape properties
            raw_properties = self.scrape()
            logger.info(f"Scraped {len(raw_properties)} raw properties")

            # Normalize data
            normalized_properties = []
            for raw_prop in raw_properties:
                try:
                    normalized = self.normalize_data(raw_prop)
                    normalized_properties.append(normalized)
                except Exception as e:
                    logger.error(f"Error normalizing property: {e}")

            logger.info(f"Normalized {len(normalized_properties)} properties")

            # Save to database
            if normalized_properties:
                self.save_to_database(normalized_properties)

            return normalized_properties

        except Exception as e:
            logger.error(f"Error running scraper: {e}", exc_info=True)
            return []
