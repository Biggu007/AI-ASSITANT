import os
import sys
import json
import webbrowser
import subprocess
from datetime import datetime
import threading
import time

# Audio and Speech Recognition
import pyttsx3
import speech_recognition as sr
from playsound import playsound

# AI and NLP
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ============================================================================
# JARVIS AI ASSISTANT - Main Class
# ============================================================================

class JARVISAssistant:
    def __init__(self):
        """Initialize JARVIS Assistant"""
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Text-to-Speech engine
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)  # Speed of speech
        self.engine.setProperty('volume', 1.0)  # Volume 0-1
        
        # Get AI API key (OpenAI or Groq for free alternative)
        self.api_key = os.getenv('OPENAI_API_KEY') or os.getenv('GROQ_API_KEY')
        self.use_groq = bool(os.getenv('GROQ_API_KEY'))
        
        self.is_running = True
        self.user_name = "Sir"
        self.greeting_done = False
        
        print("🤖 JARVIS Assistant initialized successfully!")
        self.speak("Initializing systems. How may I assist you today?")
    
    def speak(self, text):
        """Convert text to speech"""
        print(f"🎤 JARVIS: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self):
        """Listen to user voice input"""
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                print("👂 Listening...")
                audio = self.recognizer.listen(source, timeout=5)
            
            text = self.recognizer.recognize_google(audio)
            print(f"👤 You: {text}")
            return text.lower()
        
        except sr.UnknownValueError:
            self.speak("I did not understand that. Please try again.")
            return None
        except sr.RequestError:
            self.speak("Internet connection required for voice recognition.")
            return None
        except Exception as e:
            print(f"Error in listen: {e}")
            return None
    
    def get_ai_response(self, user_input):
        """Get response from AI model"""
        if not self.api_key:
            return self.handle_basic_commands(user_input)
        
        try:
            if self.use_groq:
                return self.get_groq_response(user_input)
            else:
                return self.get_openai_response(user_input)
        except Exception as e:
            print(f"Error getting AI response: {e}")
            return self.handle_basic_commands(user_input)
    
    def get_openai_response(self, user_input):
        """Get response from OpenAI API"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": "gpt-3.5-turbo",
            "messages": [
                {"role": "system", "content": "You are JARVIS, an advanced AI assistant inspired by Iron Man's AI. You are professional, intelligent, witty, and helpful. Keep responses concise for voice delivery (under 100 words)."},
                {"role": "user", "content": user_input}
            ],
            "temperature": 0.7,
            "max_tokens": 150
        }
        
        response = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=data)
        response.raise_for_status()
        
        return response.json()['choices'][0]['message']['content']
    
    def get_groq_response(self, user_input):
        """Get response from Groq API (free alternative)"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": "mixtral-8x7b-32768",
            "messages": [
                {"role": "system", "content": "You are JARVIS, an advanced AI assistant. Be professional, intelligent, and helpful. Keep responses brief."},
                {"role": "user", "content": user_input}
            ],
            "temperature": 0.7,
            "max_tokens": 150
        }
        
        response = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=data)
        response.raise_for_status()
        
        return response.json()['choices'][0]['message']['content']
    
    def handle_basic_commands(self, user_input):
        """Handle basic commands without AI"""
        commands = {
            'time': lambda: f"The current time is {datetime.now().strftime('%I:%M %p')}",
            'date': lambda: f"Today is {datetime.now().strftime('%B %d, %Y')}",
            'weather': lambda: "Please check a weather website for the latest forecast.",
            'hello': lambda: f"Hello {self.user_name}! How can I help you?",
            'goodbye': lambda: "Shutting down. Farewell.",
            'help': lambda: self.show_help(),
            'open google': lambda: self.open_application("https://google.com"),
            'open youtube': lambda: self.open_application("https://youtube.com"),
            'open chrome': lambda: self.open_application("chrome"),
            'search': lambda: self.web_search(user_input),
        }
        
        for keyword, action in commands.items():
            if keyword in user_input:
                return action()
        
        return "I'm not sure how to respond to that. You can say 'help' to see available commands."
    
    def open_application(self, app_name):
        """Open applications or websites"""
        try:
            if app_name.startswith("http"):
                webbrowser.open(app_name)
                return f"Opening {app_name}"
            else:
                subprocess.Popen(app_name)
                return f"Opening {app_name}"
        except Exception as e:
            return f"Unable to open {app_name}. Error: {str(e)}"
    
    def web_search(self, query):
        """Perform web search"""
        search_query = query.replace("search for", "").replace("search", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={search_query}")
        return f"Searching for {search_query}"
    
    def show_help(self):
        """Show available commands"""
        help_text = """
        Available commands:
        - Time: Ask for the current time
        - Date: Ask for today's date
        - Open [app]: Open applications like Chrome, Google, YouTube
        - Search [query]: Search the web
        - Weather: Get weather information
        - Goodbye: Shutdown JARVIS
        """
        return help_text
    
    def morning_greeting(self):
        """Morning greeting on startup"""
        if not self.greeting_done:
            hour = datetime.now().hour
            if 5 <= hour < 12:
                greeting = "Good morning, Sir. I hope you slept well. I'm ready to assist you."
            elif 12 <= hour < 17:
                greeting = "Good afternoon, Sir. How may I be of service?"
            else:
                greeting = "Good evening, Sir. Ready for another productive session?"
            
            self.speak(greeting)
            self.greeting_done = True
    
    def run(self):
        """Main loop - continuously listen and respond"""
        self.morning_greeting()
        
        while self.is_running:
            user_input = self.listen()
            
            if user_input:
                # Check for exit commands
                if any(word in user_input for word in ['goodbye', 'shutdown', 'exit', 'stop']):
                    self.speak("Powering down. Until next time, Sir.")
                    self.is_running = False
                    break
                
                # Get and speak response
                response = self.get_ai_response(user_input)
                self.speak(response)
            
            time.sleep(1)  # Brief pause between interactions


# ============================================================================
# Startup Integration for Windows
# ============================================================================

def setup_startup():
    """Setup JARVIS to run on Windows startup"""
    try:
        import winreg
        
        script_path = os.path.abspath(__file__)
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
        winreg.SetValueEx(key, "JARVIS", 0, winreg.REG_SZ, f'python "{script_path}"')
        winreg.CloseKey(key)
        
        print("✅ JARVIS added to Windows startup!")
    except Exception as e:
        print(f"⚠️ Could not setup startup: {e}")


# ============================================================================
# Entry Point
# ============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🤖 JARVIS AI ASSISTANT - Starting...")
    print("=" * 60)
    
    try:
        assistant = JARVISAssistant()
        assistant.run()
    except KeyboardInterrupt:
        print("\n🛑 JARVIS shutting down...")
    except Exception as e:
        print(f"❌ Error: {e}")
        input("Press Enter to exit...")
