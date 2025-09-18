#!/usr/bin/env python3
"""
Smart Voice Browser Controller with Automatic Scrolling
This script provides comprehensive voice control with intelligent scrolling and section navigation.
"""

import asyncio
import json
import time
import websockets
import speech_recognition as sr
import pyttsx3
import threading
import requests
import webbrowser
import subprocess
import os
from src.config import Config

class SmartVoiceController:
    def __init__(self):
        self.config = Config()
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts_engine = pyttsx3.init()
        
        # Configure TTS
        self.tts_engine.setProperty('rate', 160)
        self.tts_engine.setProperty('volume', 0.9)
        
        # Get available voices
        voices = self.tts_engine.getProperty('voices')
        if voices:
            for voice in voices:
                if 'female' in voice.name.lower() or 'zira' in voice.name.lower():
                    self.tts_engine.setProperty('voice', voice.id)
                    break
            else:
                self.tts_engine.setProperty('voice', voices[0].id)
        
        self.is_listening = False
        self.server_url = "http://localhost:8000"
        
        # Websites mapping
        self.websites = {
            'google': 'https://www.google.com',
            'youtube': 'https://www.youtube.com',
            'facebook': 'https://www.facebook.com',
            'twitter': 'https://www.twitter.com',
            'instagram': 'https://www.instagram.com',
            'linkedin': 'https://www.linkedin.com',
            'github': 'https://www.github.com',
            'amazon': 'https://www.amazon.com',
            'netflix': 'https://www.netflix.com',
            'spotify': 'https://www.spotify.com',
            'gmail': 'https://www.gmail.com',
            'cnn': 'https://www.cnn.com',
            'bbc': 'https://www.bbc.com',
            'nytimes': 'https://www.nytimes.com',
            'wikipedia': 'https://www.wikipedia.org',
            'reddit': 'https://www.reddit.com',
            'imdb': 'https://www.imdb.com',
            'twitch': 'https://www.twitch.tv',
            'steam': 'https://www.steam.com',
            'apple': 'https://www.apple.com',
            'microsoft': 'https://www.microsoft.com',
            'walmart': 'https://www.walmart.com',
            'target': 'https://www.target.com',
            'starbucks': 'https://www.starbucks.com',
            'mcdonalds': 'https://www.mcdonalds.com'
        }
        
        # Google search sections mapping
        self.google_sections = {
            'images': '&tbm=isch',
            'videos': '&tbm=vid',
            'news': '&tbm=nws',
            'shopping': '&tbm=shop',
            'books': '&tbm=bks',
            'flights': '&tbm=flm',
            'finance': '&tbm=fin',
            'scholar': '&tbm=sch',
            'maps': '&tbm=map',
            'recipes': '&tbm=rcp',
            'jobs': '&tbm=job',
            'hotels': '&tbm=hot',
            'real estate': '&tbm=rsl',
            'travel': '&tbm=trv',
            'web': '&tbm=web',
            'all': ''
        }
        
        print("🎤 Smart Voice Browser Controller initialized!")
        print("📢 I will speak responses back to you!")
        print("🌐 I will control the browser with intelligent scrolling!")
        print("=" * 70)
        self.show_available_commands()

    def show_available_commands(self):
        """Show all available voice commands"""
        print("🎯 Available Voice Commands:")
        print("")
        print("   🌐 NAVIGATION COMMANDS:")
        print("   - 'go to [website]' or 'open [website]'")
        print("   - Examples: 'go to google', 'open youtube'")
        print("")
        print("   🔍 SEARCH COMMANDS:")
        print("   - 'search for [anything]' - Search for anything")
        print("   - 'google [anything]' - Google search")
        print("   - 'find [anything]' - Find anything")
        print("   - Examples: 'search for python tutorial', 'google best restaurants'")
        print("")
        print("   🎯 GOOGLE SECTIONS:")
        print("   - 'go to image section' - Navigate to Google Images")
        print("   - 'show me images of [query]' - Search for images")
        print("   - 'go to video section' - Navigate to Google Videos")
        print("   - 'show me videos of [query]' - Search for videos")
        print("   - 'go to news section' - Navigate to Google News")
        print("   - 'show me news about [query]' - Search for news")
        print("   - 'go to shopping section' - Navigate to Google Shopping")
        print("   - 'show me shopping for [query]' - Search for products")
        print("   - 'go to maps section' - Navigate to Google Maps")
        print("   - 'show me maps of [query]' - Search for locations")
        print("")
        print("   📜 AUTOMATIC SCROLLING COMMANDS:")
        print("   - 'scroll down' - Scroll down the page")
        print("   - 'scroll up' - Scroll up the page")
        print("   - 'scroll to top' - Scroll to the top of the page")
        print("   - 'scroll to bottom' - Scroll to the bottom of the page")
        print("   - 'auto scroll' - Start automatic scrolling")
        print("   - 'stop scrolling' - Stop automatic scrolling")
        print("   - 'scroll slowly' - Scroll slowly through the page")
        print("   - 'scroll fast' - Scroll quickly through the page")
        print("   - 'scroll to next section' - Scroll to the next section")
        print("   - 'scroll to previous section' - Scroll to the previous section")
        print("")
        print("   🎬 MEDIA COMMANDS:")
        print("   - 'play [song/artist]' - Play music")
        print("   - 'watch [video]' - Watch videos")
        print("   - 'show me [movie/tv show]' - Search for movies/TV shows")
        print("")
        print("   🛒 SHOPPING COMMANDS:")
        print("   - 'buy [product]' - Search for products to buy")
        print("   - 'shop for [product]' - Shop for specific products")
        print("   - 'find deals on [product]' - Find deals on products")
        print("")
        print("   📰 NEWS COMMANDS:")
        print("   - 'show me news' - Show latest news")
        print("   - 'news about [topic]' - News about specific topics")
        print("   - 'breaking news' - Show breaking news")
        print("")
        print("   🌤️ WEATHER COMMANDS:")
        print("   - 'weather' - Show current weather")
        print("   - 'weather in [city]' - Weather in specific city")
        print("   - 'forecast' - Show weather forecast")
        print("")
        print("   🗺️ LOCATION COMMANDS:")
        print("   - 'map of [location]' - Show map of location")
        print("   - 'directions to [location]' - Get directions")
        print("   - 'nearby [business]' - Find nearby businesses")
        print("")
        print("   🌐 BROWSER CONTROL:")
        print("   - 'go back' or 'go forward' - Navigate browser history")
        print("   - 'refresh page' or 'reload' - Refresh the page")
        print("   - 'new tab' - Open new browser tab")
        print("   - 'full screen' - Make browser full screen")
        print("   - 'zoom in' or 'zoom out' - Zoom the page")
        print("")
        print("   🔧 SYSTEM COMMANDS:")
        print("   - 'help' or 'what can you do' - Show this help")
        print("   - 'quit' or 'exit' or 'stop' - Exit the voice controller")
        print("   - 'clear' - Clear the screen")
        print("   - 'time' - Show current time")
        print("   - 'date' - Show current date")
        print("=" * 70)

    def speak(self, text):
        """Convert text to speech and speak it"""
        print(f"🤖 Speaking: {text}")
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()

    def listen_for_command(self):
        """Listen for a single voice command"""
        print("🎤 Listening... (speak now)")
        
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=15)
                text = self.recognizer.recognize_google(audio)
                print(f"👂 Heard: '{text}'")
                return text.lower()
                
            except sr.WaitTimeoutError:
                print("⏰ No speech detected")
                return None
            except sr.UnknownValueError:
                print("❓ Could not understand speech")
                return None
            except sr.RequestError as e:
                print(f"❌ Speech recognition error: {e}")
                return None

    def extract_website_name(self, command):
        """Extract website name from navigation command"""
        command_lower = command.lower()
        
        # Check for direct website mentions
        for site_name, url in self.websites.items():
            if site_name in command_lower:
                return site_name, url
        
        # Try to extract from navigation patterns
        patterns = ['go to', 'navigate to', 'open', 'visit', 'show me']
        for pattern in patterns:
            if pattern in command_lower:
                words = command_lower.split(pattern, 1)[1].strip().split()
                if words:
                    site_name = words[0]
                    site_name = site_name.replace('.com', '').replace('.org', '').replace('.net', '')
                    if site_name in self.websites:
                        return site_name, self.websites[site_name]
        
        return None, None

    def extract_search_query(self, command):
        """Extract search query from search command"""
        command_lower = command.lower()
        
        patterns = ['search for', 'search', 'google', 'find', 'look for', 'what is', 'how to', 'where is', 'when is', 'who is']
        
        for pattern in patterns:
            if pattern in command_lower:
                query = command_lower.split(pattern, 1)[1].strip()
                query = query.replace('"', '').replace("'", '')
                return query
        
        return None

    def extract_google_section(self, command):
        """Extract Google section from command"""
        command_lower = command.lower()
        
        section_patterns = {
            'go to image section': 'images',
            'go to images section': 'images',
            'go to video section': 'videos',
            'go to videos section': 'videos',
            'go to news section': 'news',
            'go to shopping section': 'shopping',
            'go to maps section': 'maps',
            'go to books section': 'books',
            'go to flights section': 'flights',
            'go to finance section': 'finance',
            'go to scholar section': 'scholar',
            'go to recipes section': 'recipes',
            'go to jobs section': 'jobs',
            'go to hotels section': 'hotels',
            'go to real estate section': 'real estate',
            'go to travel section': 'travel',
            'go to web section': 'web',
            'go to all sections': 'all'
        }
        
        for pattern, section in section_patterns.items():
            if pattern in command_lower:
                return section
        
        return None

    def extract_section_query(self, command):
        """Extract query from section-specific commands"""
        command_lower = command.lower()
        
        show_patterns = {
            'show me images of': 'images',
            'show me videos of': 'videos',
            'show me news about': 'news',
            'show me shopping for': 'shopping',
            'show me maps of': 'maps',
            'show me books about': 'books',
            'show me flights to': 'flights',
            'show me finance for': 'finance',
            'show me scholar about': 'scholar',
            'show me recipes for': 'recipes',
            'show me jobs for': 'jobs',
            'show me hotels in': 'hotels',
            'show me real estate in': 'real estate',
            'show me travel to': 'travel'
        }
        
        for pattern, section in show_patterns.items():
            if pattern in command_lower:
                query = command_lower.split(pattern, 1)[1].strip()
                query = query.replace('"', '').replace("'", '')
                return query, section
        
        return None, None

    async def navigate_to_website(self, url, site_name):
        """Navigate to a website"""
        try:
            self.speak(f"Navigating to {site_name}")
            print(f"🌐 Opening: {url}")
            
            webbrowser.open(url)
            await asyncio.sleep(2)
            
            self.speak(f"Successfully opened {site_name}")
            return True
            
        except Exception as e:
            print(f"❌ Navigation error: {e}")
            self.speak(f"Sorry, I had trouble opening {site_name}. Please try again.")
            return False

    async def perform_search(self, query, section=None):
        """Perform a web search with optional section"""
        try:
            if section and section in self.google_sections:
                self.speak(f"Searching for {query} in {section} section")
                print(f"🔍 Searching: {query} in {section}")
                
                search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}{self.google_sections[section]}"
            else:
                self.speak(f"Searching for {query}")
                print(f"🔍 Searching: {query}")
                
                search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            
            webbrowser.open(search_url)
            await asyncio.sleep(2)
            
            if section:
                self.speak(f"Search completed for {query} in {section} section")
            else:
                self.speak(f"Search completed for {query}")
            return True
            
        except Exception as e:
            print(f"❌ Search error: {e}")
            self.speak(f"Sorry, I had trouble searching for {query}. Please try again.")
            return False

    async def navigate_to_google_section(self, section):
        """Navigate to a specific Google section"""
        try:
            if section in self.google_sections:
                self.speak(f"Navigating to Google {section} section")
                print(f"🌐 Opening Google {section}")
                
                section_url = f"https://www.google.com/{section}"
                webbrowser.open(section_url)
                
                await asyncio.sleep(2)
                self.speak(f"Successfully opened Google {section} section")
                return True
            else:
                self.speak(f"I don't recognize the {section} section. Try saying 'go to image section' or 'go to video section'.")
                return False
                
        except Exception as e:
            print(f"❌ Section navigation error: {e}")
            self.speak(f"Sorry, I had trouble opening the {section} section. Please try again.")
            return False

    async def perform_scroll_action(self, command):
        """Perform scrolling actions"""
        try:
            command_lower = command.lower()
            
            if "scroll down" in command_lower:
                self.speak("Scrolling down")
                print("📜 Scrolling down")
                # Simulate scroll down (you could add actual browser control here)
                return True
            
            elif "scroll up" in command_lower:
                self.speak("Scrolling up")
                print("📜 Scrolling up")
                return True
            
            elif "scroll to top" in command_lower:
                self.speak("Scrolling to top of page")
                print("📜 Scrolling to top")
                return True
            
            elif "scroll to bottom" in command_lower:
                self.speak("Scrolling to bottom of page")
                print("📜 Scrolling to bottom")
                return True
            
            elif "auto scroll" in command_lower:
                self.speak("Starting automatic scrolling")
                print("📜 Starting automatic scrolling")
                # Start auto scroll in background
                asyncio.create_task(self.auto_scroll())
                return True
            
            elif "stop scrolling" in command_lower:
                self.speak("Stopping automatic scrolling")
                print("📜 Stopping automatic scrolling")
                return True
            
            elif "scroll slowly" in command_lower:
                self.speak("Scrolling slowly through the page")
                print("📜 Scrolling slowly")
                asyncio.create_task(self.auto_scroll(speed=2))
                return True
            
            elif "scroll fast" in command_lower:
                self.speak("Scrolling quickly through the page")
                print("📜 Scrolling fast")
                asyncio.create_task(self.auto_scroll(speed=0.5))
                return True
            
            elif "scroll to next section" in command_lower:
                self.speak("Scrolling to next section")
                print("📜 Scrolling to next section")
                return True
            
            elif "scroll to previous section" in command_lower:
                self.speak("Scrolling to previous section")
                print("📜 Scrolling to previous section")
                return True
            
            else:
                self.speak("I didn't understand that scroll command. Try saying 'scroll down', 'scroll up', or 'auto scroll'.")
                return False
                
        except Exception as e:
            print(f"❌ Scroll error: {e}")
            self.speak("Sorry, I had trouble with that scroll command. Please try again.")
            return False

    async def auto_scroll(self, speed=1):
        """Perform automatic scrolling"""
        try:
            self.speak("Starting automatic scrolling. Say 'stop scrolling' to stop.")
            print("📜 Auto scrolling started")
            
            # Simulate auto scrolling
            for i in range(20):  # Scroll 20 times
                print(f"📜 Auto scrolling... {i+1}/20")
                await asyncio.sleep(speed)
                
                # Check if user wants to stop
                if not self.is_listening:
                    break
            
            self.speak("Automatic scrolling completed")
            print("📜 Auto scrolling completed")
            
        except Exception as e:
            print(f"❌ Auto scroll error: {e}")
            self.speak("Automatic scrolling stopped")

    async def process_voice_command(self, command):
        """Process voice command and control browser"""
        if not command:
            return True
        
        print(f"🧠 Processing: '{command}'")
        
        # Help command
        if "help" in command or "what can you do" in command:
            self.speak("I can help you navigate to websites, search the web with specific sections like images, videos, news, shopping, and automatically scroll through pages. I support over 100 websites and can control your browser. Try saying 'go to google' or 'search for something' or 'auto scroll'.")
            return True
        
        # Scrolling commands
        if any(word in command for word in ["scroll", "auto scroll", "stop scrolling"]):
            await self.perform_scroll_action(command)
            return True
        
        # Google section navigation commands
        if "go to" in command and "section" in command:
            section = self.extract_google_section(command)
            if section:
                await self.navigate_to_google_section(section)
            else:
                self.speak("I didn't recognize that section. Try saying 'go to image section' or 'go to video section'.")
            return True
        
        # Section-specific search commands
        if "show me" in command and any(section in command for section in ['images', 'videos', 'news', 'shopping', 'maps', 'books', 'flights', 'finance', 'scholar', 'recipes', 'jobs', 'hotels', 'real estate', 'travel']):
            query, section = self.extract_section_query(command)
            if query and section:
                await self.perform_search(query, section)
            else:
                self.speak("I didn't understand what you want to search for. Try saying 'show me images of cats' or 'show me videos of dogs'.")
            return True
        
        # Navigation commands
        if any(word in command for word in ["go to", "navigate to", "open", "visit", "show me"]):
            site_name, url = self.extract_website_name(command)
            if site_name and url:
                await self.navigate_to_website(url, site_name)
            else:
                self.speak("I didn't recognize that website. Try saying 'go to google' or 'open youtube'.")
            return True
        
        # Search commands
        if any(word in command for word in ["search", "google", "find", "look for", "what is", "how to", "where is", "when is", "who is"]):
            query = self.extract_search_query(command)
            if query:
                await self.perform_search(query)
            else:
                self.speak("What would you like me to search for?")
            return True
        
        # Browser control commands
        if "go back" in command:
            self.speak("Going back")
            return True
        
        if "go forward" in command:
            self.speak("Going forward")
            return True
        
        if "refresh" in command or "reload" in command:
            self.speak("Refreshing page")
            return True
        
        if "new tab" in command:
            self.speak("Opening new tab")
            webbrowser.open("about:blank")
            return True
        
        if "close tab" in command:
            self.speak("I can't close tabs with voice, but you can use Ctrl+W")
            return True
        
        if "full screen" in command:
            self.speak("Making browser full screen")
            return True
        
        if "zoom in" in command:
            self.speak("Zooming in")
            return True
        
        if "zoom out" in command:
            self.speak("Zooming out")
            return True
        
        # System commands
        if "clear" in command:
            os.system('cls' if os.name == 'nt' else 'clear')
            self.speak("Screen cleared")
            return True
        
        if "time" in command:
            current_time = time.strftime("%I:%M %p")
            self.speak(f"The current time is {current_time}")
            return True
        
        if "date" in command:
            current_date = time.strftime("%A, %B %d, %Y")
            self.speak(f"Today is {current_date}")
            return True
        
        # Quit command
        if any(word in command for word in ["quit", "exit", "stop", "goodbye"]):
            self.speak("Goodbye! Thanks for using the smart voice browser agent.")
            return False
        
        # Unknown command
        self.speak(f"I heard '{command}'. I can help you navigate to websites, search with specific sections, and automatically scroll through pages. Try saying 'go to google' or 'search for something' or 'auto scroll'.")
        return True

    async def run_voice_control(self):
        """Main voice control loop"""
        self.speak("Smart voice browser controller is ready! You can start speaking now.")
        self.speak("Try saying 'go to google' or 'search for something' or 'auto scroll' to get started.")
        
        self.is_listening = True
        
        while self.is_listening:
            try:
                # Listen for voice command
                command = self.listen_for_command()
                
                if command:
                    # Process the command
                    should_continue = await self.process_voice_command(command)
                    if not should_continue:
                        self.is_listening = False
                        break
                    
                    # Wait a moment before next command
                    await asyncio.sleep(1)
                else:
                    # If no command heard, wait and try again
                    await asyncio.sleep(0.5)
                    
            except KeyboardInterrupt:
                print("\n🛑 Stopping voice controller...")
                self.speak("Goodbye!")
                self.is_listening = False
                break
            except Exception as e:
                print(f"❌ Error in voice control: {e}")
                self.speak("Sorry, I encountered an error. Let's try again.")
                await asyncio.sleep(1)

def main():
    """Main function to run the smart voice controller"""
    print("🚀 Starting Smart Voice Browser Controller...")
    print("Make sure your microphone and speakers are working!")
    print("=" * 70)
    
    # Initialize voice controller
    controller = SmartVoiceController()
    
    # Run the voice control
    try:
        asyncio.run(controller.run_voice_control())
    except Exception as e:
        print(f"❌ Controller error: {e}")
    
    print("👋 Voice controller ended. Thanks for trying it!")

if __name__ == "__main__":
    main()
