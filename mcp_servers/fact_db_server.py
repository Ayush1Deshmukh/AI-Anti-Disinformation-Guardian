from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

FACT_DATABASE = {
    "covid_vaccines": {
        "verified_facts": [
            "COVID-19 vaccines approved by WHO are safe and effective",
            "mRNA vaccines do not alter human DNA",
            "Vaccines reduce severe illness and death",
            "India's Covaxin and Covishield are WHO approved"
        ],
        "debunked_myths": [
            "5G towers cause COVID-19",
            "Vaccines contain microchips",
            "Vaccines cause infertility",
            "COVID is just a flu"
        ],
        "sources": ["WHO", "CDC", "ICMR", "Medical journals"]
    },
    "climate_change": {
        "verified_facts": [
            "Human activities are the primary cause of recent climate change",
            "Global CO2 levels are at record highs",
            "Sea levels are rising due to thermal expansion and ice melt"
        ],
        "debunked_myths": [
            "Climate change is only a natural cycle",
            "CO2 is plant food so more is better",
            "Climate models are unreliable"
        ],
        "sources": ["IPCC", "NASA", "NOAA", "Scientific consensus"]
    },
    "politics_india": {
        "verified_facts": [
            "India is a democratic republic",
            "Elections are conducted by Election Commission of India",
            "Multiple parties participate in elections"
        ],
        "debunked_myths": [
            "EVMs can be hacked remotely",
            "Dead people vote in Indian elections regularly"
        ],
        "sources": ["Election Commission", "Supreme Court", "Verified news outlets"]
    }
}

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "server": "MCP Fact Database"})

@app.route('/search_facts', methods=['POST'])
def search_facts():
    data = request.get_json()
    topic = data.get('topic', '').lower().replace(' ', '_')
    result = FACT_DATABASE.get(topic, {
        "verified_facts": [],
        "debunked_myths": [],
        "sources": [],
        "message": f"No data found for topic: {topic}"
    })
    return jsonify({
        "topic": topic,
        "result": result,
        "timestamp": datetime.now().isoformat()
    })

@app.route('/verify_claim', methods=['POST'])
def verify_claim():
    data = request.get_json()
    claim = data.get('claim', '').lower()
    topic = data.get('topic', 'general').lower().replace(' ', '_')
    topic_data = FACT_DATABASE.get(topic, {})

    for fact in topic_data.get('verified_facts', []):
        if claim in fact.lower():
            return jsonify({
                "claim": data.get('claim'),
                "verification": "VERIFIED",
                "confidence": 0.95,
                "matched_fact": fact,
                "sources": topic_data.get('sources', []),
                "topic": topic
            })
    for myth in topic_data.get('debunked_myths', []):
        if claim in myth.lower():
            return jsonify({
                "claim": data.get('claim'),
                "verification": "DEBUNKED",
                "confidence": 0.95,
                "matched_myth": myth,
                "sources": topic_data.get('sources', []),
                "topic": topic
            })
    return jsonify({
        "claim": data.get('claim'),
        "verification": "UNKNOWN",
        "confidence": 0.1,
        "recommendation": "Requires human fact-checker review",
        "topic": topic
    })

if __name__ == "__main__":
    print("Starting MCP Fact Database Server on http://localhost:8001")
    app.run(host="0.0.0.0", port=8001, debug=True)
