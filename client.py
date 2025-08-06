"""MeteoClient class definition. Each 'public' method but the constructor consumes and endpoint."""
from __future__ import annotations

import httpx

from models import DailyForecastResponse, ForecastReport, WeatherResponse


class MeteoClient:
    """Use this class to make meteo http requests."""
        
    def __init__(self, base_url: str, timeout: float, timezone: str):
        """Set this timezone to get proper date calculations."""
        self.base_url = base_url
        self.timeout = timeout
        self.timezone = timezone
        
    def get_current_weather(self, latitude: float, longitude: float) -> WeatherResponse:
        """Retrieve the current weather on a given location."""
        service_p = {
            'latitude': latitude,
            'longitude': longitude,
            'current_weather': 'true',
        }
        json_response = self._call_service(service_p)
        return WeatherResponse.model_validate(json_response)
    
    def get_tomorrow_forecast(self, latitude: float, longitude: float) -> ForecastReport:
        """Retrieve tomorrow's temperature on a given location."""
        service_p = {
            'latitude': latitude,
            'longitude': longitude,
            'daily': 'temperature_2m_max,temperature_2m_min',
            'timezone': self.timezone,
        }
        response = DailyForecastResponse.model_validate(self._call_service(service_p))
        tomorrow_date = response.daily.time[1]
        tomorrow_max = response.daily.temperature_2m_max[1]
        tomorrow_min = response.daily.temperature_2m_min[1]
        return ForecastReport(date=tomorrow_date, temperature_max=tomorrow_max, temperature_min=tomorrow_min)
    
    def _call_service(self, service_p: dict) -> str:
        """Make the actual http call."""
        response = httpx.get(self.base_url, params=service_p, timeout=self.timeout)
        response.raise_for_status()
        return response.json()
