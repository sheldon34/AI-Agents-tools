import time
import json
import random

def trigger_iot_webhook():
    """Simulates receiving a payload from AWS IoT Core."""
    print("[Webhook] Receiving IoT payload...")
    time.sleep(1)
    # Simulate a high vibration event
    payload = {
        "machine_id": "CNC-04",
        "vibration_level": 8.5,
        "threshold": 5.0,
        "timestamp": "2025-11-28T10:00:00Z"
    }
    print(f"[Webhook] Payload received: {json.dumps(payload, indent=2)}")
    return payload

def ai_agent_analysis(payload):
    """Simulates the AI Agent analyzing the data."""
    print("\n[AI Agent] Analyzing sensor data against historical logs...")
    time.sleep(2)
    
    vibration = payload["vibration_level"]
    threshold = payload["threshold"]
    
    # Simple logic to mimic AI decision making
    if vibration > (threshold * 1.5):
        analysis = {
            "status": "CRITICAL",
            "confidence": 0.95,
            "reasoning": f"Vibration level {vibration} exceeds threshold {threshold} by >50%. Patterns match impending bearing failure.",
            "recommendation": "Immediate maintenance required."
        }
    elif vibration > threshold:
        analysis = {
            "status": "WARNING",
            "confidence": 0.75,
            "reasoning": f"Vibration level {vibration} is slightly elevated.",
            "recommendation": "Monitor closely."
        }
    else:
        analysis = {
            "status": "NORMAL",
            "confidence": 0.99,
            "reasoning": "Values within normal range.",
            "recommendation": "No action needed."
        }
        
    print(f"[AI Agent] Analysis Result: {json.dumps(analysis, indent=2)}")
    return analysis

def execute_actions(analysis, payload):
    """Simulates the branching logic and execution of actions."""
    print("\n[Workflow] Routing based on AI analysis...")
    time.sleep(1)
    
    if analysis["status"] == "CRITICAL":
        print(">>> PATH: CRITICAL INCIDENT RESPONSE")
        # Action 1: Jira Ticket
        ticket_id = f"MAINT-{random.randint(1000, 9999)}"
        print(f"   [Action 1] Created Jira Ticket {ticket_id}: 'Urgent Check: {payload['machine_id']}'")
        
        # Action 2: Slack Notification
        print(f"   [Action 2] Sent Slack Alert to #floor-managers: '⚠️ {analysis['recommendation']}'")
        
    elif analysis["status"] == "WARNING":
        print(">>> PATH: WARNING LOGGING")
        print(f"   [Action] Logged event to Maintenance Database.")
        
    else:
        print(">>> PATH: NORMAL OPERATION")
        print("   [Action] No action taken.")

def main():
    print("--- Starting Smart Manufacturing Agent Simulation (n8n Mock) ---\n")
    payload = trigger_iot_webhook()
    analysis = ai_agent_analysis(payload)
    execute_actions(analysis, payload)
    print("\n--- Simulation Complete ---")

if __name__ == "__main__":
    main()
