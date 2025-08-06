# Python Weather API Client

## Installation 
```shell
virtualenv venv
source venv/bin/activate
pip3 install -r requirements.txt
```

## You can use this client with the following code
```python
from client import MeteoClient
from config import Config 
client = MeteoClient(base_url=Config.base_url, timeout=Config.request_timeout, timezone=Config.timezone)
weather = client.get_current_weather(latitude=-34.6, longitude=-58.4)
tomorrow = client.get_tomorrow_forecast(latitude=-34.6, longitude=-58.4)
print(weather.current_weather.temperature)
print(tomorrow)
```