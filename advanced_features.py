"""
Advanced Features Module for JARVIS AI Assistant
Includes: Weather, News, Calendar, Email, Smart Home Integration
"""

import requests
from datetime import datetime, timedelta
import json


class WeatherManager:
    """Get weather information"""
    
    @staticmethod
    def get_weather(city="London"):
        """Get weather for a city using free API"""
        try:
            # Using Open-Meteo (free, no API key needed)
            url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
            
            response = requests.get(url, timeout=5)
            data = response.json()
            
            if not data.get('results'):
                return f"I couldn't find weather data for {city}."
            
            location = data['results'][0]
            lat, lon = location['latitude'], location['longitude']
            
            # Get weather data
            weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,weather_code,wind_speed_10m&temperature_unit=fahrenheit"
            weather_response = requests.get(weather_url, timeout=5)
            weather_data = weather_response.json()
            
            current = weather_data['current']
            temp = current['temperature_2m']
            wind = current['wind_speed_10m']
            
            return f"In {city}, it's currently {temp} degrees Fahrenheit with winds at {wind} kilometers per hour."
        
        except Exception as e:
            return f"I couldn't fetch weather data: {str(e)}"


class NewsManager:
    """Get latest news"""
    
    @staticmethod
    def get_news(category="general"):
        """Get latest news (requires free API key from newsapi.org)"""
        try:
            # Free tier news API
            api_key = "demo"  # Replace with actual key from https://newsapi.org
            url = f"https://newsapi.org/v2/top-headlines?country=us&category={category}&apiKey={api_key}"
            
            response = requests.get(url, timeout=5)
            data = response.json()
            
            if not data.get('articles'):
                return "I couldn't retrieve the latest news."
            
            articles = data['articles'][:3]
            news_summary = "Here are the latest headlines:\n"
            
            for i, article in enumerate(articles, 1):
                news_summary += f"{i}. {article['title']}\n"
            
            return news_summary
        
        except Exception as e:
            return f"News retrieval failed: {str(e)}"


class CalendarManager:
    """Manage calendar events and reminders"""
    
    def __init__(self):
        self.events = []
    
    def add_event(self, event_name, date_time):
        """Add an event to calendar"""
        try:
            event = {
                'name': event_name,
                'datetime': date_time,
                'created': datetime.now().isoformat()
            }
            self.events.append(event)
            return f"Event '{event_name}' added for {date_time}"
        except Exception as e:
            return f"Failed to add event: {str(e)}"
    
    def get_upcoming_events(self):
        """Get upcoming events"""
        if not self.events:
            return "You have no upcoming events."
        
        now = datetime.now()
        upcoming = [e for e in self.events if datetime.fromisoformat(e['datetime']) > now]
        
        if not upcoming:
            return "No upcoming events."
        
        response = "Your upcoming events:\n"
        for event in sorted(upcoming, key=lambda x: x['datetime'])[:5]:
            response += f"- {event['name']} at {event['datetime']}\n"
        
        return response


class SystemTaskManager:
    """Manage system tasks and automation"""
    
    @staticmethod
    def get_system_info():
        """Get system information"""
        try:
            import platform
            import psutil
            
            info = {
                'OS': platform.system(),
                'CPU': platform.processor(),
                'RAM': f"{psutil.virtual_memory().percent}% used",
                'Disk': f"{psutil.disk_usage('/').percent}% used"
            }
            
            response = f"System Info: {info['OS']}, {info['CPU']}, {info['RAM']}, {info['Disk']}"
            return response
        except Exception as e:
            return f"Could not retrieve system info: {str(e)}"
    
    @staticmethod
    def shutdown_system(delay=60):
        """Shutdown the system after delay (in seconds)"""
        import subprocess
        import os
        
        try:
            os.system(f"shutdown /s /t {delay}")
            return f"System will shutdown in {delay} seconds."
        except Exception as e:
            return f"Shutdown failed: {str(e)}"
    
    @staticmethod
    def restart_system(delay=60):
        """Restart the system"""
        import subprocess
        import os
        
        try:
            os.system(f"shutdown /r /t {delay}")
            return f"System will restart in {delay} seconds."
        except Exception as e:
            return f"Restart failed: {str(e)}"


class SmartHomeIntegration:
    """Integration with smart home devices"""
    
    def __init__(self, api_url=None, token=None):
        self.api_url = api_url
        self.token = token
        self.devices = []
    
    def add_device(self, device_name, device_type, device_id):
        """Add a smart device"""
        device = {
            'name': device_name,
            'type': device_type,
            'id': device_id,
            'status': 'off'
        }
        self.devices.append(device)
        return f"Device '{device_name}' added."
    
    def control_device(self, device_name, command):
        """Control a smart device"""
        try:
            device = next((d for d in self.devices if d['name'].lower() == device_name.lower()), None)
            
            if not device:
                return f"Device '{device_name}' not found."
            
            if command.lower() in ['on', 'turn on']:
                device['status'] = 'on'
                action = "turned on"
            elif command.lower() in ['off', 'turn off']:
                device['status'] = 'off'
                action = "turned off"
            else:
                action = command
            
            return f"{device_name} {action}."
        
        except Exception as e:
            return f"Failed to control device: {str(e)}"
    
    def list_devices(self):
        """List all connected devices"""
        if not self.devices:
            return "No devices connected."
        
        response = "Connected devices:\n"
        for device in self.devices:
            response += f"- {device['name']} ({device['type']}): {device['status']}\n"
        
        return response


# Example usage
if __name__ == "__main__":
    # Test Weather
    print(WeatherManager.get_weather("New York"))
    
    # Test Calendar
    calendar = CalendarManager()
    print(calendar.add_event("Team Meeting", "2026-06-10T14:00:00"))
    print(calendar.get_upcoming_events())
    
    # Test Smart Home
    home = SmartHomeIntegration()
    print(home.add_device("Living Room Light", "light", "light_001"))
    print(home.control_device("Living Room Light", "on"))
    print(home.list_devices())
    
    # Test System
    print(SystemTaskManager.get_system_info())
