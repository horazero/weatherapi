"""We use this to set configuration values in our small app."""

from typing import Final


class Config():
    """Set the properties you need to use thoughout the whole application."""
    
    base_url: Final[str] = 'https://api.open-meteo.com/v1/forecast'
    request_timeout: Final[float] = 10.0
    timezone: Final[str] = 'UTC'
    test_latitude: Final[float] = -34.6
    test_longitude: Final[float] = -58.4
