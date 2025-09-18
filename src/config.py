"""
Configuration management with environment variable loading
"""

import os
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Centralized configuration management"""
    
    def __init__(self):
        # API Keys
        self.deepgram_api_key: str = os.getenv("DEEPGRAM_API_KEY", "")
        self.browserbase_api_key: str = os.getenv("BROWSERBASE_API_KEY", "")
        self.browserbase_project_id: str = os.getenv("BROWSERBASE_PROJECT_ID", "")
        self.openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
        
        # Application Settings
        self.debug: bool = os.getenv("DEBUG", "false").lower() == "true"
        self.log_level: str = os.getenv("LOG_LEVEL", "info")
        self.host: str = os.getenv("HOST", "0.0.0.0")
        self.port: int = int(os.getenv("PORT", "8000"))
        
        # Voice Processing Settings
        self.whisper_model: str = "nova-2"  # Deepgram's latest model
        self.tts_rate: int = 150
        self.tts_volume: float = 0.9
        self.max_audio_duration: int = 5
        self.confidence_threshold: float = 0.7
        
        # Performance Settings
        self.ttfaa_target: float = 2.5  # Time to First Accurate Action target
        self.max_retries: int = 3
        self.timeout: int = 30
        
        # Directories
        self.sessions_dir = Path("sessions")
        self.screenshots_dir = Path("screenshots")
        self.logs_dir = Path("logs")
        
        # Create directories
        self._create_directories()
    
    def _create_directories(self):
        """Create necessary directories"""
        for directory in [self.sessions_dir, self.screenshots_dir, self.logs_dir]:
            directory.mkdir(exist_ok=True)
    
    def validate(self) -> bool:
        """Validate required configuration"""
        required_keys = ["DEEPGRAM_API_KEY", "BROWSERBASE_API_KEY", "OPENAI_API_KEY"]
        missing = [key for key in required_keys if not getattr(self, key.lower().replace("_", "_"))]
        
        if missing:
            raise ValueError(f"Missing required environment variables: {missing}")
        return True
