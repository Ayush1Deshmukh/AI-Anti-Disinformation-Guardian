from typing import Dict

class ContentAnalyzerAgent:
    def __init__(self):
        self.risk_triggers = {
            'conspiracy': ['illuminati', 'new world order', 'deep state', 'conspiracy'],
            'unverified': ['they dont want you to know', 'secret cure', 'doctors hate this'],
            'misleading': ['shocking truth', '100% guaranteed', 'miracle cure'],
            'emotional': ['wake up people', 'share before deleted', 'they are lying']
        }
    
    def analyze_content(self, content: str, source: str = "user") -> Dict:
        """Analyze content for potential misinformation markers"""
        content = content.lower()
        risk_score = 0
        triggers_found = []

        # Check for risk patterns
        for category, phrases in self.risk_triggers.items():
            for phrase in phrases:
                if phrase in content:
                    risk_score += 1
                    triggers_found.append(f"{category}: {phrase}")

        return {
            "content_length": len(content),
            "risk_score": min(risk_score, 5),  # Cap at 5
            "triggers_found": triggers_found,
            "source": source,
            "agent_type": "content_analyzer"
        }
