"""
Voice-Enabled Browser Agent - Main Application
Real-time streaming with Deepgram + Browserbase + FastAPI
Key Innovation: Continuous voice interaction with sub-200ms latency
"""

import asyncio
import logging
import time
from typing import Dict, Any
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import uvicorn

from src.voice_processor import DeepgramVoiceProcessor
from src.intent_parser import StreamingIntentParser
from src.browser_automation import StreamingBrowserAgent
from src.context_manager import ConversationContext
from src.performance_monitor import RealTimePerformanceMonitor
from src.config import Config

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('voice_agent.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class VoiceEnabledBrowserAgent:
    """Main application orchestrator"""
    
    def __init__(self):
        self.config = Config()
        self.config.validate()
        
        # Core modules
        self.voice_processor = DeepgramVoiceProcessor(self.config)
        self.intent_parser = StreamingIntentParser(self.config)
        self.browser_agent = StreamingBrowserAgent(self.config)
        self.context_manager = ConversationContext()
        self.performance_monitor = RealTimePerformanceMonitor()
        
        # FastAPI app
        self.app = FastAPI(
            title="Voice-Enabled Browser Agent",
            description="Real-time voice-controlled browser automation with Deepgram",
            version="1.0.0"
        )
        self.setup_routes()
        
    def setup_routes(self):
        """Setup FastAPI routes"""
        self.app.mount("/static", StaticFiles(directory="static"), name="static")
        
        @self.app.get("/")
        async def get_index():
            return HTMLResponse(content=self.get_streaming_html())
            
        @self.app.websocket("/ws")
        async def websocket_endpoint(websocket: WebSocket):
            await self.handle_websocket(websocket)
        
        @self.app.get("/performance")
        async def get_performance_metrics():
            return self.performance_monitor.get_metrics()
    
    def get_streaming_html(self) -> str:
        """Return HTML with real-time streaming interface"""
        return """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Voice Browser Agent - Real-Time</title>
            <style>
                * { margin: 0; padding: 0; box-sizing: border-box; }
                body { 
                    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    min-height: 100vh;
                    padding: 20px;
                }
                .container { 
                    max-width: 1200px; 
                    margin: 0 auto; 
                    background: rgba(255, 255, 255, 0.95);
                    backdrop-filter: blur(20px);
                    border-radius: 24px; 
                    padding: 40px; 
                    box-shadow: 0 32px 64px rgba(0,0,0,0.1);
                    border: 1px solid rgba(255, 255, 255, 0.2);
                }
                .header { 
                    text-align: center; 
                    margin-bottom: 50px; 
                    background: linear-gradient(45deg, #667eea, #764ba2);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    background-clip: text;
                }
                .header h1 { 
                    font-size: 3.5em; 
                    margin-bottom: 15px; 
                    font-weight: 800;
                    letter-spacing: -0.02em;
                }
                .header p { 
                    font-size: 1.3em; 
                    color: #666; 
                    font-weight: 400;
                }
                .controls { 
                    display: flex; 
                    gap: 20px; 
                    margin-bottom: 40px; 
                    justify-content: center; 
                    flex-wrap: wrap;
                }
                button { 
                    padding: 18px 36px; 
                    border: none; 
                    border-radius: 60px; 
                    cursor: pointer; 
                    font-size: 16px; 
                    font-weight: 600;
                    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
                    box-shadow: 0 8px 32px rgba(0,0,0,0.1);
                    position: relative;
                    overflow: hidden;
                }
                button::before {
                    content: '';
                    position: absolute;
                    top: 0;
                    left: -100%;
                    width: 100%;
                    height: 100%;
                    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
                    transition: left 0.5s;
                }
                button:hover::before {
                    left: 100%;
                }
                .start-btn { 
                    background: linear-gradient(45deg, #4CAF50, #45a049); 
                    color: white; 
                }
                .start-btn:hover { 
                    transform: translateY(-3px); 
                    box-shadow: 0 12px 40px rgba(76,175,80,0.4); 
                }
                .stop-btn { 
                    background: linear-gradient(45deg, #f44336, #d32f2f); 
                    color: white; 
                }
                .stop-btn:hover { 
                    transform: translateY(-3px); 
                    box-shadow: 0 12px 40px rgba(244,67,54,0.4); 
                }
                .status { 
                    padding: 24px; 
                    margin: 24px 0; 
                    border-radius: 20px; 
                    font-weight: 600;
                    text-align: center;
                    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
                    position: relative;
                    overflow: hidden;
                }
                .status::before {
                    content: '';
                    position: absolute;
                    top: 0;
                    left: -100%;
                    width: 100%;
                    height: 100%;
                    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
                    animation: shimmer 2s infinite;
                }
                @keyframes shimmer {
                    0% { left: -100%; }
                    100% { left: 100%; }
                }
                .status.listening { 
                    background: linear-gradient(45deg, #e8f5e8, #c8e6c9); 
                    color: #2e7d32;
                    animation: pulse 2s infinite;
                }
                .status.processing { 
                    background: linear-gradient(45deg, #fff3cd, #ffeaa7); 
                    color: #f57c00;
                }
                .status.ready { 
                    background: linear-gradient(45deg, #e3f2fd, #bbdefb); 
                    color: #1565c0;
                }
                .transcript { 
                    background: rgba(248, 249, 250, 0.8);
                    padding: 24px;
                    border-radius: 20px;
                    margin: 24px 0;
                    min-height: 120px;
                    backdrop-filter: blur(10px);
                }
                .confidence-bar { 
                    height: 8px; 
                    background: #e0e0e0; 
                    border-radius: 4px; 
                    margin: 15px 0; 
                    overflow: hidden;
                }
                .confidence-fill { 
                    height: 100%; 
                    background: linear-gradient(90deg, #f44336, #ff9800, #4CAF50); 
                    border-radius: 4px; 
                    transition: width 0.3s ease; 
                }
                .screenshot { 
                    max-width: 100%; 
                    height: auto; 
                    border-radius: 20px; 
                    margin: 24px 0;
                    box-shadow: 0 16px 48px rgba(0,0,0,0.15);
                }
                .log { 
                    background: linear-gradient(45deg, #2d3748, #4a5568); 
                    color: #e2e8f0; 
                    padding: 24px; 
                    border-radius: 20px; 
                    margin: 24px 0; 
                    max-height: 400px; 
                    overflow-y: auto; 
                    font-family: 'JetBrains Mono', 'Courier New', monospace; 
                    font-size: 14px;
                }
                .log h3 { 
                    margin-bottom: 18px; 
                    color: #90cdf4; 
                    font-weight: 700;
                }
                .pulse {
                    animation: pulse 2s infinite;
                }
                @keyframes pulse {
                    0% { opacity: 1; }
                    50% { opacity: 0.7; }
                    100% { opacity: 1; }
                }
                .metrics {
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                    gap: 20px;
                    margin: 24px 0;
                }
                .metric-card {
                    background: linear-gradient(45deg, #ffffff, #f8f9fa);
                    padding: 24px;
                    border-radius: 20px;
                    text-align: center;
                    border: 2px solid rgba(222, 226, 230, 0.3);
                    transition: all 0.3s ease;
                }
                .metric-card:hover {
                    transform: translateY(-4px);
                    box-shadow: 0 12px 40px rgba(0,0,0,0.1);
                }
                .metric-value {
                    font-size: 2.5em;
                    font-weight: 800;
                    color: #495057;
                    margin-bottom: 8px;
                }
                .metric-label {
                    color: #6c757d;
                    font-weight: 500;
                    font-size: 0.9em;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>🎤 Voice Browser Agent</h1>
                    <p>Real-Time Voice Control with Deepgram Streaming</p>
                </div>
                
                <div class="controls">
                    <button id="startBtn" class="start-btn">🎙️ Start Listening</button>
                    <button id="stopBtn" class="stop-btn" disabled>⏹️ Stop Listening</button>
                </div>
                
                <div id="status" class="status ready">Ready to listen...</div>
                
                <div class="metrics">
                    <div class="metric-card">
                        <div class="metric-value" id="ttfaa">0.0s</div>
                        <div class="metric-label">Time to Action</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value" id="confidence">0%</div>
                        <div class="metric-label">Confidence</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value" id="commands">0</div>
                        <div class="metric-label">Commands</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-value" id="grade">-</div>
                        <div class="metric-label">Performance</div>
                    </div>
                </div>
                
                <div class="transcript">
                    <h3>Live Transcript</h3>
                    <div id="transcript">Click "Start Listening" to begin...</div>
                    <div class="confidence-bar">
                        <div id="confidenceFill" class="confidence-fill" style="width: 0%"></div>
                    </div>
                    <div id="confidenceText">Confidence: 0%</div>
                </div>
                
                <div id="screenshot-container" style="display: none;">
                    <h3>Current Browser View</h3>
                    <img id="screenshot" class="screenshot" alt="Browser screenshot">
                </div>
                
                <div class="log">
                    <h3>Real-Time Activity Log</h3>
                    <div id="log"></div>
                </div>
            </div>
            
            <script>
                let ws = null;
                let isListening = false;
                let mediaRecorder = null;
                let audioStream = null;
                let commandCount = 0;
                
                const startBtn = document.getElementById('startBtn');
                const stopBtn = document.getElementById('stopBtn');
                const status = document.getElementById('status');
                const transcript = document.getElementById('transcript');
                const confidenceFill = document.getElementById('confidenceFill');
                const confidenceText = document.getElementById('confidenceText');
                const log = document.getElementById('log');
                const screenshot = document.getElementById('screenshot');
                const screenshotContainer = document.getElementById('screenshot-container');
                
                function connect() {
                    const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
                    const host = window.location.host;
                    ws = new WebSocket(`${protocol}//${host}/ws`);
                    
                    ws.onopen = function() {
                        addLog('✅ Connected to server');
                        updateStatus('ready', 'Connected to server');
                    };
                    
                    ws.onmessage = function(event) {
                        const data = JSON.parse(event.data);
                        handleMessage(data);
                    };
                    
                    ws.onclose = function() {
                        addLog('❌ Disconnected from server');
                        updateStatus('ready', 'Disconnected from server');
                        setTimeout(connect, 3000);
                    };
                }
                
                function handleMessage(data) {
                    switch(data.type) {
                        case 'status':
                            updateStatus(data.level, data.message);
                            break;
                        case 'transcript':
                            updateTranscript(data.text, data.confidence);
                            break;
                        case 'screenshot':
                            screenshot.src = 'data:image/png;base64,' + data.image;
                            screenshotContainer.style.display = 'block';
                            break;
                        case 'log':
                            addLog(data.message);
                            break;
                        case 'command':
                            addLog(`🔧 Executing: ${JSON.stringify(data.command, null, 2)}`);
                            break;
                        case 'metrics':
                            updateMetrics(data.metrics);
                            break;
                        case 'confirmation':
                            showConfirmationDialog(data.message);
                            break;
                        case 'tts_feedback':
                            speakText(data.message);
                            break;
                    }
                }
                
                function showConfirmationDialog(message) {
                    if (confirm(message)) {
                        ws.send(JSON.stringify({type: 'confirmation_response', confirmed: true}));
                    } else {
                        ws.send(JSON.stringify({type: 'confirmation_response', confirmed: false}));
                    }
                }
                
                function speakText(text) {
                    if ('speechSynthesis' in window) {
                        const utterance = new SpeechSynthesisUtterance(text);
                        utterance.rate = 0.9;
                        utterance.pitch = 1;
                        speechSynthesis.speak(utterance);
                    }
                }
                
                function updateStatus(level, message) {
                    status.textContent = message;
                    status.className = `status ${level}`;
                }
                
                function updateTranscript(text, confidence) {
                    transcript.innerHTML = `<div class="pulse">${text}</div>`;
                    const confidencePercent = Math.round(confidence * 100);
                    confidenceFill.style.width = confidencePercent + '%';
                    confidenceText.textContent = `Confidence: ${confidencePercent}%`;
                    document.getElementById('confidence').textContent = confidencePercent + '%';
                }
                
                function updateMetrics(metrics) {
                    if (metrics.ttfaa) {
                        document.getElementById('ttfaa').textContent = metrics.ttfaa.toFixed(2) + 's';
                    }
                    if (metrics.command_success) {
                        commandCount++;
                        document.getElementById('commands').textContent = commandCount;
                    }
                }
                
                function addLog(message) {
                    const timestamp = new Date().toLocaleTimeString();
                    log.innerHTML += `[${timestamp}] ${message}<br>`;
                    log.scrollTop = log.scrollHeight;
                }
                
                async function startListening() {
                    try {
                        audioStream = await navigator.mediaDevices.getUserMedia({ audio: true });
                        mediaRecorder = new MediaRecorder(audioStream);
                        
                        mediaRecorder.ondataavailable = function(event) {
                            if (ws && ws.readyState === WebSocket.OPEN) {
                                ws.send(JSON.stringify({
                                    type: 'audio_data',
                                    audio: event.data
                                }));
                            }
                        };
                        
                        mediaRecorder.start(100); // Send data every 100ms
                        
                        isListening = true;
                        startBtn.disabled = true;
                        stopBtn.disabled = false;
                        updateStatus('listening', '🎙️ Listening for voice commands...');
                        
                    } catch (error) {
                        addLog('❌ Error accessing microphone: ' + error.message);
                    }
                }
                
                function stopListening() {
                    if (mediaRecorder) {
                        mediaRecorder.stop();
                    }
                    if (audioStream) {
                        audioStream.getTracks().forEach(track => track.stop());
                    }
                    
                    isListening = false;
                    startBtn.disabled = false;
                    stopBtn.disabled = true;
                    updateStatus('ready', 'Ready to listen...');
                }
                
                startBtn.onclick = startListening;
                stopBtn.onclick = stopListening;
                
                connect();
            </script>
        </body>
        </html>
        """
    
    async def handle_websocket(self, websocket: WebSocket):
        """Handle WebSocket connections with real-time audio streaming"""
        await websocket.accept()
        session_id = await self.context_manager.create_session()
        
        try:
            while True:
                data = await websocket.receive_json()
                await self.process_message(websocket, session_id, data)
        except WebSocketDisconnect:
            await self.context_manager.end_session(session_id)
            logger.info(f"Session {session_id} ended")
    
    async def process_message(self, websocket: WebSocket, session_id: str, data: Dict[str, Any]):
        """Process incoming messages with real-time streaming"""
        try:
            if data.get("type") == "start_listening":
                await self.start_voice_session(websocket, session_id)
            elif data.get("type") == "stop_listening":
                await self.stop_voice_session(session_id)
            elif data.get("type") == "audio_data":
                await self.process_audio_data(websocket, session_id, data["audio"])
                
        except Exception as e:
            logger.error(f"Error processing message: {e}")
            # Track error in performance monitor
            self.performance_monitor.track_error(f"websocket_error: {type(e).__name__}")
            await websocket.send_json({
                "type": "error",
                "message": f"Error: {str(e)}"
            })
    
    async def process_audio_data(self, websocket: WebSocket, session_id: str, audio_data: bytes):
        """Process incoming audio data and send to Deepgram"""
        try:
            # Send audio data to Deepgram for real-time processing
            await self.voice_processor.send_audio(audio_data)
        except Exception as e:
            logger.error(f"Error processing audio data: {e}")
            self.performance_monitor.track_error(f"audio_processing_error: {type(e).__name__}")
            await websocket.send_json({
                "type": "error",
                "message": f"Audio processing error: {str(e)}"
            })
    
    async def start_voice_session(self, websocket: WebSocket, session_id: str):
        """Start real-time voice session with Deepgram"""
        try:
            await websocket.send_json({
                "type": "status",
                "level": "listening",
                "message": "🎙️ Starting real-time voice streaming..."
            })
            
            # Initialize browser
            await self.browser_agent.initialize()
            
            # Start Deepgram streaming
            await self.voice_processor.start_listening(
                callback=lambda text, meta: asyncio.create_task(
                    self.process_streaming_transcript(websocket, session_id, text, meta)
                ),
                session_id=session_id
            )
            
            logger.info(f"Real-time voice session started for {session_id}")
            
        except Exception as e:
            logger.error(f"Error starting voice session: {e}")
            await websocket.send_json({
                "type": "error",
                "message": f"Failed to start voice session: {str(e)}"
            })
    
    async def process_streaming_transcript(self, websocket: WebSocket, session_id: str, 
                                        transcript: str, meta: Dict[str, Any]):
        """Process streaming transcript with real-time feedback"""
        try:
            # Track performance metrics
            self.performance_monitor.track_confidence(meta.get("confidence", 0))
            
            # Send transcript to UI
            await websocket.send_json({
                "type": "transcript",
                "text": transcript,
                "confidence": meta.get("confidence", 0),
                "is_final": meta.get("is_final", False)
            })
            
            if meta.get("is_final"):
                # Process final transcript
                context = self.context_manager.get_context(session_id)
                command = await self.intent_parser.parse_streaming_command(
                    transcript, context, meta.get("confidence", 0), True
                )
                
                if command:
                    if command.get("action") == "confirmation_needed":
                        await websocket.send_json({
                            "type": "confirmation",
                            "message": f"Confirm: {command['command']['label']}?"
                        })
                    else:
                        # Execute command
                        await websocket.send_json({
                            "type": "status",
                            "level": "processing",
                            "message": "🚀 Executing command..."
                        })
                        
                        start_time = time.time()
                        result = await self.browser_agent.execute_streaming_command(command, context)
                        end_time = time.time()
                        
                        # Track TTFAA
                        self.performance_monitor.track_ttfaa(start_time, end_time)
                        
                        # Update context
                        await self.context_manager.update(session_id, command, result)
                        
                        # Send results
                        if result.get("screenshot"):
                            await websocket.send_json({
                                "type": "screenshot",
                                "image": result["screenshot"]
                            })
                        
                        await websocket.send_json({
                            "type": "log",
                            "message": f"✅ {result.get('response', 'Command completed')}"
                        })
                        
                        # Send performance metrics
                        await websocket.send_json({
                            "type": "metrics",
                            "metrics": {
                                "ttfaa": end_time - start_time,
                                "command_success": result.get("status") == "success"
                            }
                        })
                        
        except Exception as e:
            logger.error(f"Error processing streaming transcript: {e}")
            await websocket.send_json({
                "type": "error",
                "message": f"Error processing transcript: {str(e)}"
            })
    
    async def stop_voice_session(self, session_id: str):
        """Stop voice processing session"""
        try:
            await self.voice_processor.stop_listening()
            logger.info(f"Voice session stopped for {session_id}")
        except Exception as e:
            logger.error(f"Error stopping voice session: {e}")

def main():
    """Main entry point"""
    agent = VoiceEnabledBrowserAgent()
    
    # Create necessary directories
    from pathlib import Path
    Path("static").mkdir(exist_ok=True)
    Path("sessions").mkdir(exist_ok=True)
    Path("screenshots").mkdir(exist_ok=True)
    Path("logs").mkdir(exist_ok=True)
    
    # Start the server
    uvicorn.run(
        agent.app,
        host=agent.config.host,
        port=agent.config.port,
        log_level=agent.config.log_level
    )

if __name__ == "__main__":
    main()
