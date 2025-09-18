"""
Context management for maintaining conversation state and session data
Key Innovation: Real-time context updates with intelligent pruning
"""

import json
import logging
import uuid
import asyncio
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List, Optional

logger = logging.getLogger(__name__)

class ConversationContext:
    """Manages conversation context and session state"""
    
    def __init__(self):
        self.sessions: Dict[str, Dict[str, Any]] = {}
        self.sessions_dir = Path("sessions")
        self.sessions_dir.mkdir(exist_ok=True)
        self._locks: Dict[str, asyncio.Lock] = {}
    
    async def create_session(self) -> str:
        """Create a new conversation session"""
        session_id = str(uuid.uuid4())
        self.sessions[session_id] = {
            "id": session_id,
            "created_at": datetime.now().isoformat(),
            "history": [],
            "current_url": None,
            "page_title": None,
            "dom_snapshot": {},
            "user_preferences": {},
            "recent_actions": [],
            "extracted_data": [],
            "status": "active"
        }
        
        logger.info(f"Created session {session_id}")
        return session_id
    
    async def update(self, session_id: str, command: Dict[str, Any], result: Dict[str, Any]) -> None:
        """Update session with new interaction"""
        if session_id not in self.sessions:
            logger.warning(f"Session {session_id} not found")
            return
        
        # Get or create lock for this session
        if session_id not in self._locks:
            self._locks[session_id] = asyncio.Lock()
        
        async with self._locks[session_id]:
            interaction = {
                "command": command,
                "result": result,
                "timestamp": datetime.now().isoformat(),
                "screenshot": result.get("screenshot") if result.get("action") == "navigate" else None
            }
            
            self.sessions[session_id]["history"].append(interaction)
            
            # Update current state
            self._update_current_state(session_id, command, result)
            
            # Prune old history to maintain performance
            self._prune_history(session_id)
            
            # Save session to disk
            await self._save_session(session_id)
            
            logger.info(f"Updated session {session_id}")
    
    def _update_current_state(self, session_id: str, command: Dict[str, Any], result: Dict[str, Any]) -> None:
        """Update current state based on command and result"""
        session = self.sessions[session_id]
        
        # Track current page
        if command.get("action") == "navigate":
            session["current_url"] = result.get("url")
            session["page_title"] = result.get("title")
        
        # Track DOM snapshot
        if result.get("dom_snapshot"):
            session["dom_snapshot"] = result["dom_snapshot"]
        
        # Track form data
        if command.get("action") == "type":
            if "form_data" not in session:
                session["form_data"] = {}
            session["form_data"][command.get("target", "unknown")] = command.get("value")
        
        # Track search history
        if command.get("action") == "search":
            if "search_history" not in session:
                session["search_history"] = []
            session["search_history"].append(command.get("value"))
        
        # Track extracted data
        if command.get("action") == "extract":
            if "extracted_data" not in session:
                session["extracted_data"] = []
            session["extracted_data"].extend(result.get("data", []))
        
        # Track recent actions
        session["recent_actions"].append({
            "action": command.get("action"),
            "target": command.get("target"),
            "timestamp": datetime.now().isoformat()
        })
        
        # Keep only last 10 actions
        if len(session["recent_actions"]) > 10:
            session["recent_actions"] = session["recent_actions"][-10:]
    
    def _prune_history(self, session_id: str) -> None:
        """Prune old history to maintain performance"""
        session = self.sessions[session_id]
        
        # Keep only last 50 interactions
        if len(session["history"]) > 50:
            session["history"] = session["history"][-50:]
    
    async def _save_session(self, session_id: str) -> None:
        """Save session to disk for persistence"""
        try:
            session_file = self.sessions_dir / f"{session_id}.json"
            with open(session_file, 'w') as f:
                json.dump(self.sessions[session_id], f, indent=2)
        except Exception as e:
            logger.error(f"Error saving session {session_id}: {e}")
    
    async def end_session(self, session_id: str) -> None:
        """End a conversation session"""
        if session_id in self.sessions:
            self.sessions[session_id]["status"] = "ended"
            self.sessions[session_id]["ended_at"] = datetime.now().isoformat()
            await self._save_session(session_id)
            logger.info(f"Ended session {session_id}")
    
    def get_context(self, session_id: str) -> Dict[str, Any]:
        """Get current context for a session"""
        session = self.sessions.get(session_id, {})
        return {
            "current_url": session.get("current_url"),
            "page_title": session.get("page_title"),
            "recent_actions": session.get("recent_actions", [])[-5:],  # Last 5 actions
            "extracted_data": session.get("extracted_data", [])[-10:],  # Last 10 extractions
            "search_history": session.get("search_history", [])[-5:],  # Last 5 searches
            "dom_snapshot": session.get("dom_snapshot", {}),
            "user_preferences": session.get("user_preferences", {})
        }
    
    def list_sessions(self) -> List[Dict[str, Any]]:
        """List all active sessions"""
        return [
            {
                "id": session_id,
                "created_at": session["created_at"],
                "status": session["status"],
                "interaction_count": len(session.get("history", [])),
                "current_url": session.get("current_url")
            }
            for session_id, session in self.sessions.items()
        ]
    
    def get_session(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Get full session data"""
        return self.sessions.get(session_id)
