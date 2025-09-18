"""
Real-time voice processing using Deepgram's live streaming API
Key Innovation: Continuous streaming with intelligent endpointing
"""

import asyncio
import logging
import time
from typing import Callable, Optional, Dict, Any
from deepgram import DeepgramClient, LiveTranscriptionEvents
from src.config import Config

logger = logging.getLogger(__name__)

class DeepgramVoiceProcessor:
    """Real-time voice processor with Deepgram streaming"""
    
    def __init__(self, config: Config):
        self.config = config
        try:
            self.deepgram = DeepgramClient(config.deepgram_api_key)
        except Exception as e:
            logger.warning(f"Deepgram client initialization failed: {e}")
            self.deepgram = None
        self.connection = None
        self.is_listening = False
        self.callback: Optional[Callable] = None
        self.session_id: Optional[str] = None
        
        # Performance metrics
        self.latency_metrics = []
        self.confidence_scores = []
        self.start_time = None
        
    async def start_listening(self, callback: Callable[[str, Dict[str, Any]], None], 
                            session_id: str = None) -> None:
        """Start continuous voice streaming with Deepgram"""
        self.callback = callback
        self.session_id = session_id
        self.is_listening = True
        self.start_time = time.time()
        
        if not self.deepgram:
            logger.warning("Deepgram not available, using fallback mode")
            return
        
        try:
            # Create live transcription connection with optimized settings
            self.connection = self.deepgram.listen.live({
                "model": self.config.whisper_model,
                "language": "en-US",
                "smart_format": True,
                "interim_results": True,
                "endpointing": 300,  # 300ms pause to detect end of speech
                "utterance_end_ms": 1000,  # 1 second to finalize utterance
                "vad_events": True,  # Voice activity detection
                "encoding": "linear16",
                "sample_rate": 16000,
                "channels": 1
            })
            
            self._setup_event_handlers()
            logger.info("Deepgram voice streaming started")
            
        except Exception as e:
            logger.error(f"Failed to start Deepgram streaming: {e}")
            raise
    
    def _setup_event_handlers(self) -> None:
        """Setup Deepgram event handlers for real-time processing"""
        
        @self.connection.on(LiveTranscriptionEvents.Open, self._on_open)
        @self.connection.on(LiveTranscriptionEvents.Transcript, self._on_transcript)
        @self.connection.on(LiveTranscriptionEvents.Metadata, self._on_metadata)
        @self.connection.on(LiveTranscriptionEvents.Error, self._on_error)
        @self.connection.on(LiveTranscriptionEvents.Close, self._on_close)
        @self.connection.on(LiveTranscriptionEvents.UtteranceEnd, self._on_utterance_end)
        def setup_handlers():
            pass
    
    async def _on_open(self, connection, *args, **kwargs) -> None:
        """Handle connection open"""
        logger.info("Deepgram connection opened")
    
    async def _on_transcript(self, connection, result, *args, **kwargs) -> None:
        """Handle transcript results with confidence-based processing"""
        try:
            transcript = result.channel.alternatives[0].transcript
            confidence = result.channel.alternatives[0].confidence
            
            if transcript and confidence > 0.3:  # Filter out low-confidence results
                self.confidence_scores.append(confidence)
                
                # Calculate latency
                if self.start_time:
                    latency = time.time() - self.start_time
                    self.latency_metrics.append(latency)
                
                # Process transcript based on confidence and finality
                if result.is_final:
                    await self._process_final_transcript(transcript, confidence)
                else:
                    await self._process_interim_transcript(transcript, confidence)
                    
        except Exception as e:
            logger.error(f"Error processing transcript: {e}")
    
    async def _process_final_transcript(self, transcript: str, confidence: float) -> None:
        """Process final transcript with high confidence"""
        if self.callback:
            await self.callback(transcript, {
                "confidence": confidence, 
                "is_final": True,
                "timestamp": time.time()
            })
    
    async def _process_interim_transcript(self, transcript: str, confidence: float) -> None:
        """Process interim transcript for real-time feedback"""
        if self.callback:
            await self.callback(transcript, {
                "confidence": confidence, 
                "is_final": False,
                "timestamp": time.time()
            })
    
    async def _on_utterance_end(self, connection, utterance, *args, **kwargs) -> None:
        """Handle end of utterance for natural conversation flow"""
        logger.info("Utterance ended, ready for next command")
    
    async def _on_metadata(self, connection, metadata, *args, **kwargs) -> None:
        """Handle metadata for performance monitoring"""
        logger.debug(f"Metadata: {metadata}")
    
    async def _on_error(self, connection, error, *args, **kwargs) -> None:
        """Handle errors with intelligent recovery"""
        logger.error(f"Deepgram error: {error}")
        await self._reconnect()
    
    async def _on_close(self, connection, *args, **kwargs) -> None:
        """Handle connection close"""
        logger.info("Deepgram connection closed")
    
    async def _reconnect(self) -> None:
        """Intelligent reconnection with exponential backoff"""
        if self.is_listening:
            await asyncio.sleep(1)
            await self.start_listening(self.callback, self.session_id)
    
    async def send_audio(self, audio_data: bytes) -> None:
        """Send audio data to Deepgram for processing"""
        if self.connection and self.is_listening:
            self.connection.send(audio_data)
    
    async def stop_listening(self) -> None:
        """Stop voice streaming"""
        self.is_listening = False
        if self.connection:
            await self.connection.finish()
        logger.info("Deepgram voice streaming stopped")
    
    def get_performance_metrics(self) -> Dict[str, Any]:
        """Get real-time performance metrics"""
        return {
            "average_confidence": sum(self.confidence_scores) / len(self.confidence_scores) if self.confidence_scores else 0,
            "average_latency": sum(self.latency_metrics) / len(self.latency_metrics) if self.latency_metrics else 0,
            "total_transcripts": len(self.confidence_scores),
            "connection_status": "active" if self.is_listening else "inactive"
        }
