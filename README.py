#import datetime

class AgricultureAdvisoryAgent:
    def __init__(self, crop_type):
        self.crop_type = crop_type
        
    def get_recommendation(self, soil_moisture, temperature, humidity):
        """
        Decision engine: Analyzes sensor data to provide advice.
        In a production system, this method would call a trained ML model.
        """
        advice = []
        
        # Heuristic Logic
        if soil_moisture < 30:
            advice.append("CRITICAL: Soil moisture is low. Activate irrigation immediately.")
        elif soil_moisture > 70:
            advice.append("WARNING: High soil moisture detected. Check drainage to prevent root rot.")
        
        if temperature > 35:
            advice.append("ADVISORY: High heat stress predicted. Consider applying mulch or temporary shade.")
            
        if humidity > 80 and temperature < 20:
            advice.append("WARNING: High fungal disease risk. Monitor crops for mildew.")
            
        if not advice:
            advice.append("Conditions are optimal for current crop growth.")
            
        return advice

# --- Implementation ---
# 1. Initialize the agent for a specific crop (e.g., Tomatoes)
agent = AgricultureAdvisoryAgent(crop_type="Tomato")

# 2. Simulated sensor input
sensor_data = {
    "soil_moisture": 25,  # Percentage
    "temperature": 38,    # Celsius
    "humidity": 60        # Percentage
}

# 3. Get and print advisory
recommendations = agent.get_recommendation(**sensor_data)

print(f"--- Smart Advisory for {agent.crop_type} ---")
print(f"Timestamp: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")
for note in recommendations:
    print(f"* {note}")
