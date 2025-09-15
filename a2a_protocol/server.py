from flask import Flask, request, jsonify
import uuid
from agents.content_analyzer import ContentAnalyzerAgent
from agents.fact_checker import FactCheckerAgent

app = Flask(__name__)

# Initialize agents
content_agent = ContentAnalyzerAgent()
fact_agent = FactCheckerAgent()

@app.route("/tasks/send", methods=["POST"])
def handle_task():
    """Basic A2A endpoint to accept agent tasks for analysis or fact-checking."""
    data = request.get_json()
    task_id = data.get("id") or str(uuid.uuid4())
    message = data.get("message", {})
    text = ""
    if isinstance(message, dict) and "parts" in message:
        parts = message["parts"]
        if isinstance(parts, list) and parts:
            text = parts[0].get("text", "")
    elif isinstance(message, str):
        text = message

    response_text = ""
    if "analyze content:" in text.lower():
        content = text.split("analyze content:")[-1].strip()
        result = content_agent.analyze_content(content, "a2a")
        response_text = "Content Analysis:\n"
        response_text += f"Risk Score: {result.get('risk_score', 'N/A')}\n"
        response_text += "Concerns: " + ', '.join(result.get('triggers_found', ['N/A'])) + "\n"
        response_text += f"Full Output: {str(result)[:150]}..."
    elif "fact check:" in text.lower():
        claim = text.split("fact check:")[-1].strip()
        result = fact_agent.verify_claim(claim)
        response_text = f"Fact Check:\nClaim: {claim}\nVerification: {result['verification']}\nConfidence: {result['confidence']}"
    else:
        response_text = "Specify 'analyze content: [text]' or 'fact check: [claim]' in the message."

    return jsonify({
        "id": task_id,
        "result": response_text
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "agents": ["content_analyzer", "fact_checker"]})

if __name__ == "__main__":
    print("A2A server running on http://localhost:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
