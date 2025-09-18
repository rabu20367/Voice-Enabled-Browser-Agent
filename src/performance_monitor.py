"""
Real-time performance monitoring with Deepgram metrics
Key Innovation: Continuous latency and accuracy tracking
"""

import time
import logging
from typing import Dict, Any, List
from collections import deque
import statistics

logger = logging.getLogger(__name__)

class RealTimePerformanceMonitor:
    """Real-time performance monitoring and metrics collection"""
    
    def __init__(self):
        self.metrics = {
            "ttfaa": deque(maxlen=100),  # Time to First Accurate Action
            "transcription_latency": deque(maxlen=100),
            "intent_parsing_time": deque(maxlen=100),
            "browser_execution_time": deque(maxlen=100),
            "confidence_scores": deque(maxlen=100),
            "error_rate": deque(maxlen=100)
        }
        
    def track_ttfaa(self, start_time: float, end_time: float) -> None:
        """Track Time to First Accurate Action"""
        ttfaa = end_time - start_time
        self.metrics["ttfaa"].append(ttfaa)
        logger.info(f"TTFAA: {ttfaa:.2f}s")
    
    def track_transcription_latency(self, latency: float) -> None:
        """Track transcription latency from Deepgram"""
        self.metrics["transcription_latency"].append(latency)
    
    def track_intent_parsing_time(self, parsing_time: float) -> None:
        """Track intent parsing time"""
        self.metrics["intent_parsing_time"].append(parsing_time)
    
    def track_browser_execution_time(self, execution_time: float) -> None:
        """Track browser execution time"""
        self.metrics["browser_execution_time"].append(execution_time)
    
    def track_confidence(self, confidence: float) -> None:
        """Track confidence scores"""
        self.metrics["confidence_scores"].append(confidence)
    
    def track_error(self, error_type: str) -> None:
        """Track errors for error rate calculation"""
        self.metrics["error_rate"].append(error_type)
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get real-time performance summary"""
        return {
            "average_ttfaa": statistics.mean(self.metrics["ttfaa"]) if self.metrics["ttfaa"] else 0,
            "average_transcription_latency": statistics.mean(self.metrics["transcription_latency"]) if self.metrics["transcription_latency"] else 0,
            "average_confidence": statistics.mean(self.metrics["confidence_scores"]) if self.metrics["confidence_scores"] else 0,
            "error_rate": len(self.metrics["error_rate"]) / max(sum(len(v) for v in self.metrics.values()), 1),
            "total_commands": len(self.metrics["ttfaa"]),
            "performance_grade": self._calculate_performance_grade()
        }
    
    def _calculate_performance_grade(self) -> str:
        """Calculate performance grade based on metrics"""
        avg_ttfaa = statistics.mean(self.metrics["ttfaa"]) if self.metrics["ttfaa"] else 0
        avg_confidence = statistics.mean(self.metrics["confidence_scores"]) if self.metrics["confidence_scores"] else 0
        
        if avg_ttfaa < 2.0 and avg_confidence > 0.8:
            return "A"
        elif avg_ttfaa < 3.0 and avg_confidence > 0.7:
            return "B"
        elif avg_ttfaa < 4.0 and avg_confidence > 0.6:
            return "C"
        else:
            return "D"
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get current metrics for API response"""
        return self.get_performance_summary()
