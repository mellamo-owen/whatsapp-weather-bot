#!/usr/bin/env python3
"""
WEATHER ALERT TELEGRAM BOT
Fetches weather data and sends alerts via Telegram
"""

import requests
import json
import time
import threading
from datetime import datetime

# ============================================
# CONFIGURATION (REPLACE WITH YOURS!)
# ============================================

# Get these from Telegram:
# 1. Message @BotFather to create bot, get TOKEN
# 2. Message @userinfobot to get your CHAT_ID
TELEGRAM_TOKEN = "YOUR_BOT_TOKEN_HERE"  # Get from @BotFather
CHAT_ID = "YOUR_CHAT_ID_HERE"           # Get from @userinfobot

# Location (Nairobi coordinates)
LATITUDE = -1.286389
LONGITUDE = 36.817223

# Alert settings
CHECK_INTERVAL = 3600  # Check every hour (seconds)
RAIN_THRESHOLD = 0.5   # Alert if rain > 0.5mm

# ============================================
# HELPER FUNCTIONS
# ============================================

def get_weather():
    """
    Fetch weather from Open-Meteo API (free, no API key needed)
    Returns: dict with temperature, rain, wind speed
    """
    url = f"https://api.open-meteo.com/v1/forecast?latitude={LATITUDE}&longitude={LONGITUDE}&current_weather=true&daily=rain_sum&timezone=Africa/Nairobi"
    
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        
        # Current weather
        current = data.get('current_weather', {})
        temperature = current.get('temperature', 0)
        wind_speed = current.get('windspeed', 0)
        
        # Today's rain forecast
        daily_rain = data.get('daily', {}).get('rain_sum', [0])
        rain_today = daily_rain[0] if daily_rain else 0
        
        return {
            'temperature': temperature,
            'wind_speed': wind_speed,
            'rain_today': rain_today,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    except Exception as e:
        print(f"❌ Weather API error: {e}")
        return None

def send_telegram_message(message):
    """Send message via Telegram Bot API"""
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        'chat_id': CHAT_ID,
        'text': message,
        'parse_mode': 'HTML'
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        if response.status_code == 200:
            print("✅ Message sent to Telegram")
            return True
        else:
            print(f"❌ Telegram error: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return False

def format_weather_message(weather):
    """Create formatted weather message with emojis"""
    temp = weather['temperature']
    rain = weather['rain_today']
    wind = weather['wind_speed']
    
    # Temperature emoji
    if temp > 25:
        temp_emoji = "🔥 Hot"
    elif temp < 18:
        temp_emoji = "❄️ Cold"
    else:
        temp_emoji = "👍 Mild"
    
    # Rain alert
    if rain > RAIN_THRESHOLD:
        rain_emoji = "🌧️⚠️ WILL RAIN"
        rain_advice = "Don't forget your umbrella! ☔"
    else:
        rain_emoji = "☀️ No rain"
        rain_advice = "Enjoy the weather! 😎"
    
    message = f"""
🌍 <b>WEATHER ALERT - NAIROBI</b>
━━━━━━━━━━━━━━━━━━━━━

🌡️ <b>Temperature:</b> {temp}°C ({temp_emoji})
☔ <b>Rain Forecast:</b> {rain}mm {rain_emoji}
💨 <b>Wind Speed:</b> {wind} km/h

📝 <b>Advice:</b> {rain_advice}

⏰ <i>Updated: {weather['timestamp']}</i>

━━━━━━━━━━━━━━━━━━━━━
<b>🤖 Weather Bot</b> - Stay informed!
"""
    return message.strip()

def check_and_alert():
    """Main function to check weather and send alerts"""
    print(f"\n🔍 Checking weather at {datetime.now().strftime('%H:%M:%S')}")
    
    weather = get_weather()
    if weather:
        message = format_weather_message(weather)
        send_telegram_message(message)
        
        # Save to log file
        with open('weather_log.txt', 'a') as f:
            log_entry = f"{weather['timestamp']} - Temp: {weather['temperature']}°C, Rain: {weather['rain_today']}mm\n"
            f.write(log_entry)
    else:
        error_msg = "⚠️ Unable to fetch weather data. Please check connection."
        send_telegram_message(error_msg)

def run_scheduler():
    """Run the bot on a schedule"""
    print("""
╔════════════════════════════════════════════╗
║     🌤️  WEATHER ALERT TELEGRAM BOT        ║
║     Python Automation + Telegram API      ║
╚════════════════════════════════════════════╝

🤖 Bot Configuration:
   • Checking every hour
   • Rain threshold: {}mm
   • Alerts sent to your Telegram

📝 To stop: Press Ctrl+C
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""".format(RAIN_THRESHOLD))
    
    # Check immediately on start
    check_and_alert()
    
    # Then check on schedule
    while True:
        time.sleep(CHECK_INTERVAL)
        check_and_alert()

def test_once():
    """Test the bot once without scheduling"""
    print("🧪 Running test...")
    weather = get_weather()
    if weather:
        print("\n📊 Weather Data:")
        print(f"   Temperature: {weather['temperature']}°C")
        print(f"   Rain today: {weather['rain_today']}mm")
        print(f"   Wind: {weather['wind_speed']} km/h")
        
        print("\n📨 Would you like to send a test message? (y/n)")
        response = input().lower()
        if response == 'y':
            message = format_weather_message(weather)
            send_telegram_message(message)
    else:
        print("❌ Failed to get weather data")

if __name__ == "__main__":
    print("\n📱 WEATHER BOT SETUP")
    print("━━━━━━━━━━━━━━━━━━━━━")
    print("1. Test mode (single check)")
    print("2. Scheduled mode (runs continuously)")
    
    choice = input("\nSelect mode (1 or 2): ").strip()
    
    if choice == '2':
        if TELEGRAM_TOKEN == "YOUR_BOT_TOKEN_HERE":
            print("\n⚠️  Please configure your Telegram token first!")
            print("1. Open Telegram and search for @BotFather")
            print("2. Create a new bot and copy the token")
            print("3. Edit this file and set TELEGRAM_TOKEN")
        else:
            run_scheduler()
    else:
        test_once()
