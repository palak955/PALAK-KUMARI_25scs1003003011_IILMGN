import time
import random
from datetime import datetime

# ==========================================
# SYSTEM 1: WATER POLLUTION REDUCTION
# Source: [cite: 1-39]
# ==========================================
class WaterMonitor:
    def __init__(self):
        # Defining safe ranges based on standard environmental logic
        self.safe_ph_min = 6.5
        self.safe_ph_max = 8.5
        self.safe_turbidity_max = 5.0  # NTU
        self.safe_metal_max = 0.5      # ppm

    def sense_environment(self):
        """Simulates sensing pH, turbidity, and temperature [cite: 7, 26]"""
        # Simulating sensors with random values
        current_ph = round(random.uniform(3.0, 9.0), 2) # Random pH between 3 and 9
        turbidity = round(random.uniform(1.0, 10.0), 2)
        temperature = round(random.uniform(15.0, 30.0), 2)
        metal_level = round(random.uniform(0.0, 2.0), 2) # Simulated metal sensor
        return current_ph, turbidity, temperature, metal_level

    def ai_analyze(self, ph, turbidity, temp, metal):
        """The AI Brain: Compares data, predicts contamination, suggests treatment [cite: 9-14]"""
        status = "SAFE"
        alert_msg = ""
        treatment = "None"

        # Check for Acid Contamination
        if ph < self.safe_ph_min:
            status = "CONTAMINATED (ACIDIC)"
            treatment = "Add Neutralizer (Lime)" # 
            alert_msg = f"ALERT: pH Level {ph} is critical!"

        # Check for Metal/Turbidity Contamination
        elif metal > self.safe_metal_max or turbidity > self.safe_turbidity_max:
            status = "CONTAMINATED (METALLIC/DIRTY)"
            treatment = "Start Filtration/Precipitation" # [cite: 21]
            alert_msg = f"ALERT: High Metal/Turbidity detected!"

        return status, alert_msg, treatment

    def run_cycle(self):
        print("\n---  WATER MONITORING SYSTEM ---")
        ph, turb, temp, metal = self.sense_environment()
        print(f"[Sensor Data] pH: {ph} | Turbidity: {turb} | Temp: {temp}°C")
        
        status, alert, treatment = self.ai_analyze(ph, turb, temp, metal)
        
        if status != "SAFE":
            print(f"[AI Decision] Status: {status}")
            print(f"[Action] {treatment}") # [cite: 19]
            print(f"[Notification] {alert}") # [cite: 15]
        else:
            print("[AI Decision] Water Quality is within safe limits.")

# ==========================================
# SYSTEM 2: AIR POLLUTION REDUCTION
# Source: [cite: 40-71]
# ==========================================
class AirMonitorDrone:
    def __init__(self):
        self.co2_limit = 400 # ppm
        self.so2_limit = 20  # ppb

    def drone_patrol(self):
        """Simulates drone flying and reading gas levels [cite: 46-48]"""
        # Randomly generating gas levels
        co2_level = random.randint(300, 550)
        so2_level = random.randint(5, 50)
        return co2_level, so2_level

    def activate_umbrella_purifier(self, gas_type, level):
        """Simulates sending signal to stationary purifier [cite: 54, 64]"""
        print(f"   >>>   ACTIVATING UMBRELLA PURIFIER for {gas_type} (Level: {level})")
        print(f"   >>> Adjusting filtration system... [Cleaning in progress]") # [cite: 65]
        time.sleep(1)
        print(f"   >>> Air quality restored. Purifier entering sleep mode.") # [cite: 67]

    def run_cycle(self):
        print("\n---   AIR MONITORING DRONE ---")
        co2, so2 = self.drone_patrol()
        print(f"[Drone Readings] CO2: {co2}ppm | SO2: {so2}ppb")

        # AI Decision Logic [cite: 51-52]
        if so2 > self.so2_limit:
            print("[AI Alert] Toxic Gas (SO2) Detected!")
            self.activate_umbrella_purifier("Sulfur Dioxide", so2)
        elif co2 > self.co2_limit:
            print("[AI Alert] High CO2 Detected!")
            self.activate_umbrella_purifier("CO2", co2)
        else:
            print("[AI Decision] Air quality is SAFE.")

# ==========================================
# SYSTEM 3: LAND & VEGETATION IMPACT
# Source: [cite: 72-100]
# ==========================================
class LandMonitor:
    def __init__(self):
        self.emission_threshold = 1000 # Tons
        self.credits_per_tree = 0.02   # Mock value: 1 tree absorbs 0.02 tons

    def measure_emissions(self):
        """Simulates measuring total CO2 emissions from machines [cite: 78]"""
        return random.randint(800, 1200)

    def calculate_offsets(self, emissions):
        """Calculates carbon credits and trees needed [cite: 82, 84]"""
        excess = max(0, emissions - self.emission_threshold)
        trees_needed = int(excess / self.credits_per_tree)
        return excess, trees_needed

    def run_cycle(self):
        print("\n---  LAND & REFORESTATION MONITOR ---")
        current_emissions = self.measure_emissions()
        print(f"[Satellite Data] Total Mining Emissions: {current_emissions} tons")

        excess, trees = self.calculate_offsets(current_emissions)
        
        # Logic to finance reforestation [cite: 95-96]
        if excess > 0:
            print(f"[AI Analysis] Limit exceeded by {excess} tons.")
            print(f"[Compliance] Required Carbon Credits: {excess}") # [cite: 93]
            print(f"[Action Plan] FINANCE PLANTING of {trees} trees in restoration zone.") 
        else:
            print("[AI Analysis] Emissions within compliant limits.")

# ==========================================
# MAIN CONTROL LOOP
# Source: [cite: 101]
# ==========================================
def main():
    # Initialize all systems
    water_system = WaterMonitor()
    air_system = AirMonitorDrone()
    land_system = LandMonitor()

    print("Initializing Mining Environment Protection AI...")
    print("Press Ctrl+C to stop the monitoring.")
    time.sleep(2)

    try:
        while True:
            # Get current timestamp for logging [cite: 35]
            print(f"\n\n=== MONITORING CYCLE: {datetime.now().strftime('%H:%M:%S')} ===")
            
            # Run Water Module
            water_system.run_cycle()
            time.sleep(1) 

            # Run Air Module
            air_system.run_cycle()
            time.sleep(1)

            # Run Land Module
            land_system.run_cycle()
            
            print("\n------------------------------------------------")
            print("System sleeping for 5 seconds before next scan...")
            time.sleep(5) # Simulates the continuous loop gap

    except KeyboardInterrupt:
        print("\n\n[System] Monitoring Stopped by User.")

if __name__ == "__main__":
    main()