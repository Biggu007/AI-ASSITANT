# 📖 JARVIS Setup Guide - Complete Instructions

## 🎯 Goal
Create a voice-activated AI assistant (like JARVIS) that starts with your computer and responds to voice commands.

---

## ⚡ Quick Setup (5 minutes)

### Step 1: Install Python
1. Download Python 3.11+ from https://www.python.org/downloads/
2. **Important**: Check ✅ "Add Python to PATH" during installation
3. Verify installation:
   ```bash
   python --version
   ```

### Step 2: Download Code
1. Click **Code** → **Download ZIP** on GitHub
2. Extract the ZIP file to a folder (e.g., `C:\JARVIS`)

### Step 3: Install Dependencies
1. Open Command Prompt (`Win + R` → type `cmd`)
2. Navigate to your folder:
   ```bash
   cd C:\JARVIS
   ```
3. Run installer:
   ```bash
   install.bat
   ```
   Or manually install:
   ```bash
   pip install -r requirements.txt
   ```

### Step 4: Get API Key (FREE)
1. Go to **https://console.groq.com/keys**
2. Create free account (use Google/GitHub to sign up)
3. Copy your API key

### Step 5: Configure API Key
1. In your JARVIS folder, find `.env.example`
2. Right-click → **Open with** → **Notepad**
3. Replace `your_groq_api_key_here` with your actual key:
   ```
   GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxx
   ```
4. **Save As** → `Save as type: All Files` → name it `.env`
5. Save in the same folder as `main.py`

### Step 6: Test JARVIS
```bash
python main.py
```

Listen for greeting, then speak commands:
- "What time is it?"
- "Open Google"
- "Search for Python"

---

## 🖥️ Setup Windows Startup (Optional)

Make JARVIS start automatically when you turn on your PC:

### Method 1: Using Python Script
```python
import os
import winreg

script_path = os.path.abspath("main.py")
key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, 
                     r"Software\Microsoft\Windows\CurrentVersion\Run", 
                     0, winreg.KEY_SET_VALUE)
winreg.SetValueEx(key, "JARVIS", 0, winreg.REG_SZ, f'python "{script_path}"')
winreg.CloseKey(key)
print("✅ JARVIS added to startup!")
```

### Method 2: Manual Registry Edit
1. Press `Win + R` → type `regedit`
2. Navigate to: `HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run`
3. Right-click → **New** → **String Value**
4. Name: `JARVIS`
5. Value: `python "C:\path\to\main.py"`

### Method 3: Startup Folder (Easiest)
1. Press `Win + R` → type `shell:startup`
2. Create a shortcut to `main.py` here
3. JARVIS will launch on every startup

---

## 🔧 Troubleshooting

### ❌ "ModuleNotFoundError: No module named 'pyaudio'"

**Solution:**
```bash
pip install pipwin
pipwin install pyaudio
```

### ❌ Microphone Not Detected

**Checklist:**
- [ ] Microphone is plugged in
- [ ] Not muted in Windows Settings
- [ ] Microphone is set as default device
- [ ] Test in Voice Recorder app

**Fix:**
1. Settings → System → Sound → Volume
2. Check microphone is enabled
3. Test levels are working

### ❌ "JARVIS is not speaking"

**Check:**
1. Speakers are plugged in and not muted
2. Volume is not at 0
3. Try: `python -m pyttsx3 test`

### ❌ API Key Error

**Verify:**
1. `.env` file exists in same folder as `main.py`
2. API key is correct
3. Internet connection is working
4. Reload environment: `pip install python-dotenv`

### ❌ "Speech Recognition Timeout"

**Causes:**
- Microphone is picking up no sound
- Noise level too high
- Microphone sensitivity too low

**Solution:**
- Speak closer to microphone
- Reduce background noise
- Check microphone input in Windows Settings

---

## 🎯 Commands Reference

| Command | Example |
|---------|---------|
| Time | "What time is it?" |
| Date | "What's today's date?" |
| Web Search | "Search for Python tutorials" |
| Open App | "Open Chrome", "Open Google" |
| Web Browser | "Go to YouTube" |
| Shutdown | "Goodbye", "Shutdown", "Exit" |
| Help | "What can you do?" |

---

## 🚀 Advanced Features

### Adding Custom Commands

Edit `main.py` in the `handle_basic_commands` method:

```python
def handle_basic_commands(self, user_input):
    commands = {
        'my custom command': lambda: "Your response here",
        'another command': lambda: "Another response",
    }
    # ... rest of code
```

### Integrating with Smart Home

Use the `advanced_features.py` module:

```python
from advanced_features import SmartHomeIntegration

home = SmartHomeIntegration()
home.add_device("Living Room Light", "light", "light_001")
home.control_device("Living Room Light", "on")
```

### Getting Weather Updates

```python
from advanced_features import WeatherManager

weather = WeatherManager.get_weather("New York")
print(weather)
```

---

## 📋 System Requirements

| Requirement | Minimum | Recommended |
|-------------|---------|------------|
| OS | Windows 10 | Windows 11 |
| Python | 3.8 | 3.11+ |
| RAM | 2GB | 4GB+ |
| Internet | Required | Broadband |
| Microphone | USB/Built-in | Good Quality |

---

## 🔐 Security Tips

1. **Never share your API key** publicly
2. Keep `.env` file in `.gitignore` (already done)
3. Use free tier keys with rate limits
4. Monitor API usage for unexpected costs
5. Use Groq (free) instead of OpenAI ($)

---

## 💡 Pro Tips

1. **Speed up responses**: Lower `max_tokens` in API calls
2. **Better accuracy**: Use a quality microphone
3. **Quieter output**: Adjust `engine.setProperty('volume', 0.7)`
4. **Faster speech**: Increase `rate` to 200
5. **Multiple users**: Create separate `.env` files

---

## 🆘 Need Help?

1. Check **README.md** for overview
2. Read error messages carefully
3. Search GitHub Issues
4. Create new Issue with:
   - Error message
   - Steps to reproduce
   - Your system info
   - Code snippet (if applicable)

---

## 📚 Useful Resources

- Python Installation: https://realpython.com/installing-python/
- Groq API: https://console.groq.com
- OpenAI API: https://platform.openai.com
- SpeechRecognition: https://github.com/Uberi/speech_recognition
- pyttsx3: https://pyttsx3.readthedocs.io

---

## 🎉 You're All Set!

Your personal JARVIS is ready to help. Start with:
```bash
python main.py
```

Enjoy! 🚀
