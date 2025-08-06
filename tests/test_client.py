"""Test module for the weather client."""
import unittest

from client import MeteoClient
from config import Config


class ApiTest(unittest.TestCase):
    """Test cases for testing our small app."""

    def test_get_current_weather(self) -> None:
        """Use this to test the get_current_weather method."""
        client = MeteoClient(Config.base_url, Config.request_timeout, Config.timezone)
        response = client.get_current_weather(latitude=Config.test_latitude, longitude=Config.test_longitude)
        self.assertEqual(response.latitude, Config.test_latitude)

    def test_get_tomorrow_forecast(self) -> None:
        """Use this to test the tomorrow forecast functionality."""
        client = MeteoClient(Config.base_url, Config.request_timeout, Config.timezone)
        response = client.get_tomorrow_forecast(latitude=Config.test_latitude, longitude=Config.test_latitude)
        self.assertNotEqual(response.date, None)
