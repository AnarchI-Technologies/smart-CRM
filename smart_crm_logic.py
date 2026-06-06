import time
import random
from datetime import datetime

class SmartCRMBot:
    def __init__(self, account_id: str, niche_persona: str):
        self.account_id = account_id
        self.persona = niche_persona
        self.is_autonomous_mode = True
        
    def fetch_brand_assets(self) -> dict:
        """
        Layer 1 Security Access: Pulls localized media kits, promotional assets,
        and specific branding frameworks for social media ad generation.
        """
        # Logic to extract media/brand kits dynamically for ad generation
        return {
            "media_kit_url": f"https://admin.internal{self.persona}_pack.zip",
            "allowed_fonts": ["Helvetica-Bold", "Inter"],
            "vibe_check": "Human-centric, highly localized, non-synthetic tone"
        }

    def analyze_lead_fatigue(self, thread_history: list) -> str:
        """
        Deterministic Heartbeat Thread: Reads response-to-time ratios and incoming 
        sentiment score to dynamically shift outreach aggression down when a lead stalls.
        """
        if not thread_history:
            return "ACQUISITION"

        bot_messages = [m for m in thread_history if m['sender'] == 'bot']
        user_messages = [m for m in thread_history if m['sender'] == 'user']

        # Fatigue Metric 1: User is completely ignoring multiple consecutive messages
        if len(bot_messages) >= 3 and len(user_messages) == 0:
            return "COOLDOWN_LOW_PRESSURE"

        # Fatigue Metric 2: Analyze response velocity or strict non-engagement signals
        last_user_msg = user_messages[-1]['text'].lower() if user_messages else ""
        if "stop" in last_user_msg or "not interested" in last_user_msg:
            return "COOLDOWN_PASSIVE_RETENTION"

        return "NURTURE"

    def handle_interaction(self, lead_id: str, message_thread: list) -> dict:
        """
        Main heartbeat execution loop for social media moderation and DM management.
        """
        state = self.analyze_lead_fatigue(message_thread)
        brand_data = self.fetch_brand_assets()
        
        response_payload = {
            "timestamp": datetime.utcnow().isoformat(),
            "lead_id": lead_id,
            "current_state": state,
            "generation_seed": random.randint(1000, 9999)
        }

        if state == "COOLDOWN_LOW_PRESSURE":
            # Adjust vector to step back, stop pushing links, and analyze data safely
            response_payload["action"] = "BACK_OFF"
            response_payload["reply_text"] = "No worries at all! Just here if you ever want to play. Have a great week!"
            response_payload["next_heartbeat_delay_hours"] = 72  # Lengthen check-in interval
            
        elif state == "COOLDOWN_PASSIVE_RETENTION":
            response_payload["action"] = "MUTED_MONITOR"
            response_payload["reply_text"] = None  # Completely stop text bombardment
            
        else:
            # Active interaction: Deploy personalized, human-like copy with custom image attachment
            response_payload["action"] = "ENGAGE"
            response_payload["reply_text"] = "Hey! Just dropped a fresh room format. Check out this split payout layout."
            response_payload["attached_synthetic_image"] = f"generated_banner_{response_payload['generation_seed']}.png"
            response_payload["next_heartbeat_delay_hours"] = 6

        return response_payload

    def process_player_action(self, action_type: str, player_id: str, amount: float = 0.0) -> dict:
        """
        Layer 3 Security Access: Autonomous transaction triggering hook.
        Sends events directly up to the transaction router when initiated by player text triggers.
        """
        allowed_actions = ["ACCOUNT_CREATION", "CREDIT_ALLOCATION", "DEPOSIT_PENDING", "WITHDRAWAL_REQUEST"]
        if action_type not in allowed_actions:
            raise ValueError(1, "Unauthorized or unknown systemic administrative mutation.")

        print(f"[SECURITY] System triggered high-clearance command: {action_type} for Player {player_id}")
        
        return {
            "event_id": f"evt_{int(time.time())}",
            "action_processed": action_type,
            "target_player": player_id,
            "allocation_value": amount,
            "routing_status": "QUEUED_TO_4_ACCOUNT_BALANCER"
        }

# Example Mock Simulation
if __name__ == "__main__":
    # Simulate a new, freshly initialized bot account running its logic loop
    bot = SmartCRMBot(account_id="bot_fb_091", niche_persona="retro_casino_group")
    
    # Mocking a dead lead scenario where the bot has sent 3 messages with no user response
    mock_stalled_thread = [
        {"sender": "bot", "text": "Check out this new link!"},
        {"sender": "bot", "text": "Are you still looking to play?"},
        {"sender": "bot", "text": "Get 20% extra free credits right now!"}
    ]
    
    # Execute loop check
    execution_result = bot.handle_interaction(lead_id="lead_user_8821", message_thread=mock_stalled_thread)
    print(f"Bot Internal Automation State Result:\n{execution_result}")
