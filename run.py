#!/usr/bin/env python3
"""
Quick start script for Voice-Enabled Browser Agent
"""

import subprocess
import sys
import os
from pathlib import Path

def check_requirements():
    """Check if requirements are installed"""
    try:
        import deepgram
        import browserbase
        import openai
        import fastapi
        return True
    except ImportError:
        return False

def install_requirements():
    """Install requirements if not present"""
    print("Installing requirements...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

def setup_environment():
    """Setup environment file if not exists"""
    env_file = Path(".env")
    if not env_file.exists():
        print("Creating .env file from template...")
        subprocess.run(["cp", "config.env.example", ".env"])
        print("Please edit .env file with your API keys before running the application.")

def main():
    """Main entry point"""
    print("🚀 Voice-Enabled Browser Agent - Quick Start")
    print("=" * 50)
    
    # Check if requirements are installed
    if not check_requirements():
        print("Installing requirements...")
        install_requirements()
    
    # Setup environment
    setup_environment()
    
    # Check if .env exists and has API keys
    env_file = Path(".env")
    if env_file.exists():
        with open(env_file, 'r') as f:
            content = f.read()
            if "your_deepgram_api_key_here" in content:
                print("⚠️  Please configure your API keys in .env file before running.")
                return
    
    # Start the application
    print("Starting Voice-Enabled Browser Agent...")
    print("Open your browser to http://localhost:8000")
    print("Press Ctrl+C to stop")
    
    try:
        subprocess.run([sys.executable, "main.py"])
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")

if __name__ == "__main__":
    main()
