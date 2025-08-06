"""Models used as interfaces between the endpoints."""
from __future__ import annotations

from pydantic import BaseModel


class CurrentWeather(BaseModel):
    """Add more properties if needed."""

    temperature: float
    time: str


class DailyForecast(BaseModel):
    """A daily forecast of tomorrow temperature."""

    time: list[str]
    temperature_2m_max: list[float]
    temperature_2m_min: list[float]


class WeatherResponse(BaseModel):
    """A Wrapper to get the current weather."""

    latitude: float
    longitude: float
    timezone: str
    current_weather: CurrentWeather


class DailyForecastResponse(BaseModel):
    """A Wrapper for a daily forecast."""

    latitude: float
    longitude: float
    timezone: str
    daily: DailyForecast


class ForecastReport(BaseModel):
    """You can add more properties if needed."""

    date: str
    temperature_max: float
    temperature_min: float
