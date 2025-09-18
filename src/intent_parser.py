"""
Intelligent intent parser with LLM orchestration and real-time context
Key Innovation: Streaming intent parsing with confidence-based execution
"""

import json
import logging
import asyncio
from typing import Dict, Any, List, Optional
import openai
from src.config import Config

logger = logging.getLogger(__name__)

class StreamingIntentParser:
    """Real-time intent parser with LLM orchestration"""
    
    def __init__(self, config: Config):
        self.config = config
        # Initialize OpenAI client with proper configuration
        try:
            self.openai_client = openai.OpenAI(api_key=config.openai_api_key)
        except Exception as e:
            logger.warning(f"OpenAI client initialization failed: {e}")
            self.openai_client = None
        self.context_buffer = []
        self.pending_commands = []
        
    async def parse_streaming_command(self, transcript: str, context: Dict[str, Any], 
                                    confidence: float, is_final: bool) -> Optional[Dict[str, Any]]:
        """Parse streaming transcript with intelligent buffering"""
        
        if not is_final:
            # Interim result - buffer for context
            self.context_buffer.append({
                "text": transcript,
                "confidence": confidence,
                "timestamp": asyncio.get_event_loop().time()
            })
            return None
        
        # Final result - process with full context
        full_context = self._build_context(context)
        command = await self._parse_with_llm(transcript, full_context, confidence)
        
        if command and command.get("confidence", 0) > 0.7:
            return command
        elif command and command.get("confidence", 0) > 0.5:
            # Medium confidence - add to pending for confirmation
            self.pending_commands.append(command)
            return {"action": "confirmation_needed", "command": command}
        elif command and command.get("confidence", 0) > 0.3:
            # Low confidence - require clarification
            return {"action": "clarification_needed", "command": command, "message": f"I'm not sure about '{transcript}'. Could you please clarify what you'd like me to do?"}
        else:
            return None
    
    def _build_context(self, session_context: Dict[str, Any]) -> Dict[str, Any]:
        """Build comprehensive context for LLM parsing"""
        return {
            "recent_transcripts": self.context_buffer[-5:],  # Last 5 transcripts
            "current_url": session_context.get("current_url"),
            "page_title": session_context.get("page_title"),
            "recent_actions": session_context.get("recent_actions", [])[-3:],
            "dom_snapshot": session_context.get("dom_snapshot", {}),
            "user_preferences": session_context.get("user_preferences", {})
        }
    
    async def _parse_with_llm(self, transcript: str, context: Dict[str, Any], 
                            confidence: float) -> Dict[str, Any]:
        """Parse command using LLM with rich context"""
        if not self.openai_client:
            return self._fallback_parsing(transcript, confidence)
            
        try:
            prompt = f"""
            You are an intelligent browser automation assistant. Parse this voice command into a structured action.
            
            Context:
            - Current page: {context.get('current_url', 'Unknown')}
            - Page title: {context.get('page_title', 'Unknown')}
            - Recent actions: {context.get('recent_actions', [])}
            - Recent transcripts: {[t['text'] for t in context.get('recent_transcripts', [])]}
            - DOM elements: {context.get('dom_snapshot', {}).get('interactive_elements', [])}
            
            Command: "{transcript}"
            Confidence: {confidence}
            
            Respond with JSON:
            {{
                "action": "navigate|click|type|search|extract|scroll|add_to_cart|checkout",
                "target": "element description or URL",
                "value": "input text if needed",
                "selector": "CSS selector if applicable",
                "confidence": 0.0-1.0,
                "requires_confirmation": true/false,
                "label": "Human-readable description",
                "entities": {{"key": "value"}}
            }}
            """
            
            response = await self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1,
                max_tokens=300
            )
            
            result = json.loads(response.choices[0].message.content)
            result["confidence"] = min(result.get("confidence", 0.5) * confidence, 1.0)
            return result
            
        except Exception as e:
            logger.error(f"LLM parsing error: {e}")
            return self._fallback_parsing(transcript, confidence)
    
    def _fallback_parsing(self, transcript: str, confidence: float) -> Dict[str, Any]:
        """Fallback parsing using pattern matching when LLM is not available"""
        transcript_lower = transcript.lower()
        
        # Simple pattern matching for common commands
        if any(word in transcript_lower for word in ["go to", "navigate to", "visit"]):
            return {
                "action": "navigate",
                "target": transcript,
                "confidence": confidence * 0.8,
                "requires_confirmation": False,
                "label": f"Navigate to {transcript}"
            }
        elif any(word in transcript_lower for word in ["search", "find", "look for"]):
            return {
                "action": "search",
                "target": "search box",
                "value": transcript,
                "confidence": confidence * 0.8,
                "requires_confirmation": False,
                "label": f"Search for {transcript}"
            }
        elif any(word in transcript_lower for word in ["click", "press", "tap"]):
            return {
                "action": "click",
                "target": transcript,
                "confidence": confidence * 0.7,
                "requires_confirmation": False,
                "label": f"Click {transcript}"
            }
        elif any(word in transcript_lower for word in ["type", "enter", "input"]):
            return {
                "action": "type",
                "target": "text input",
                "value": transcript,
                "confidence": confidence * 0.7,
                "requires_confirmation": False,
                "label": f"Type {transcript}"
            }
        else:
            return {
                "action": "unknown",
                "target": transcript,
                "confidence": confidence * 0.5,
                "requires_confirmation": True,
                "label": f"Process: {transcript}"
            }
    
    async def get_supported_commands(self) -> List[Dict[str, str]]:
        """Get list of supported commands for the UI"""
        return [
            {"command": "navigate", "example": "Go to google.com"},
            {"command": "search", "example": "Search for red shoes under 50 dollars"},
            {"command": "click", "example": "Click the search button"},
            {"command": "type", "example": "Type 'hello world' in the text box"},
            {"command": "extract", "example": "Extract all product names"},
            {"command": "scroll", "example": "Scroll down"},
            {"command": "add_to_cart", "example": "Add the first item to cart"},
            {"command": "checkout", "example": "Proceed to checkout"}
        ]
