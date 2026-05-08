#!/usr/bin/env python3
"""
WHATSAPP WEATHER BOT - Working Version
Number: 0748704041
"""

import requests
import os
import webbrowser
from datetime import datetime

# ============================================
# YOUR WHATSAPP NUMBER (Kenyan format)
# ============================================
# Remove the leading 0, add 254
WHATSAPP_NUMBER = "254748704041"  # 0748704041 -> 254748704041

# ============================================
# GET WEATHER
# ============================================

def get_weather():
    """Get current temperature in Nairobi"""
    url = "https://api.open-meteo.com/v1/forecast?latitude=-1.286389&longitude=36.817223&current_weather=true"
    
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        temp = data['current_weather']['temperature']
        return temp
    except Exception as e:
        print(f"Error: {e}")
        return None

# ============================================
# CREATE MESSAGE
# ============================================

def create_message(temp):
    """Create weather message"""
    current_time = datetime.now().strftime("%H:%M")
    date = datetime.now().strftime("%d/%m/%Y")
    
    # Advice based on temperature
    if temp > 25:
        advice = " Hot day! Stay hydrated "
    elif temp < 18:
        advice = " Cool day! Wear a jacket "
    else:
        advice = " Perfect weather! Enjoy "
    
    message = f""" *NAIROBI WEATHER UPDATE* 
━━━━━━━━━━━━━━━━━━━━━
 Date: {date}
 Time: {current_time}
 Temperature: {temp}°C
 Advice: {advice}
━━━━━━━━━━━━━━━━━━━━━
Weather Bot | Stay informed!"""
    
    return message

# ============================================
# SEND TO WHATSAPP
# ============================================

def send_to_whatsapp(message):
    """Send message using WhatsApp URL scheme"""
    
    # Encode message for URL
    encoded_msg = message.replace(" ", "%20")
    encoded_msg = encoded_msg.replace("\n", "%0A")
    encoded_msg = encoded_msg.replace("*", "%2A")
    encoded_msg = encoded_msg.replace("_", "%5F")
    
    # Create WhatsApp URL
    url = f"https://wa.me/{WHATSAPP_NUMBER}?text={encoded_msg}"
    
    # Open in browser/Termux
    os.system(f"termux-open-url '{url}'")
    
    print("\n" + "="*50)
    print(" WhatsApp opened!")
    print(" Message is pre-filled")
    print(" Just press SEND")
    print("="*50)

def send_to_whatsapp_web(message):
    """Alternative: Use WhatsApp Web"""
    encoded_msg = message.replace(" ", "%20").replace("\n", "%0A")
    url = f"https://web.whatsapp.com/send?phone={WHATSAPP_NUMBER}&text={encoded_msg}"
    webbrowser.open(url)
    print("\n WhatsApp Web opened - Scan QR code if needed")

# ============================================
# MAIN
# ============================================

def main():
    print("\n" + "╔" + "═"*48 + "╗")
    print("║" + " "*12 + "🌤️ WEATHER BOT 🌤️" + " "*18 + "║")
    print("╚" + "═"*48 + "╝")
    
    print(f"\n Sending to: {WHATSAPP_NUMBER}")
    print(f"   (0748704041)\n")
    
    print("🔄 Fetching Nairobi weather...")
    temp = get_weather()
    
    if temp is None:
        print("❌ Could not get weather. Check internet!")
        return
    
    message = create_message(temp)
    
    print("\n YOUR WEATHER UPDATE:")
    print("-"*50)
    print(message)
    print("-"*50)
    
    choice = input("\n Send to WhatsApp? (y/n): ")
    
    if choice.lower() == 'y':
        send_to_whatsapp(message)
        print("\n✅ Done! Check your WhatsApp!")
    else:
        print("❌ Cancelled")

if __name__ == "__main__":
    main()

