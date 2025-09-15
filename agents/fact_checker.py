import requests
import json
from typing import Dict, List

class FactCheckerAgent:
    def __init__(self, mcp_server_url: str = "http://localhost:8001"):
        self.mcp_server_url = mcp_server_url
        self.session = requests.Session()
    
    def verify_claim(self, claim: str, topic: str = "general") -> Dict:
        """Verify a single claim using MCP fact database"""
        try:
            response = self.session.post(
                f"{self.mcp_server_url}/verify_claim",
                json={"claim": claim, "topic": topic},
                timeout=10
            )
            if response.status_code == 200:
                result = response.json()
                result["agent_type"] = "fact_checker"
                return result
            return {
                "claim": claim,
                "verification": "ERROR",
                "confidence": 0.0,
                "error": f"MCP server returned status {response.status_code}",
                "agent_type": "fact_checker"
            }
        except requests.exceptions.RequestException as e:
            return {
                "claim": claim,
                "verification": "ERROR",
                "confidence": 0.0,
                "error": f"MCP server connection failed: {str(e)}",
                "agent_type": "fact_checker"
            }
    
    def batch_verify(self, claims: List[str], topic: str = "general") -> List[Dict]:
        """Verify multiple claims efficiently"""
        results = []
        for claim in claims:
            result = self.verify_claim(claim, topic)
            results.append(result)
        return results

# Quick test
if __name__ == "__main__":
    checker = FactCheckerAgent()
    test_claims = [
        "COVID vaccines are safe and effective",
        "5G towers cause coronavirus",
        "Climate change is caused by human activities"
    ]
    for claim in test_claims:
        print(checker.verify_claim(claim))
