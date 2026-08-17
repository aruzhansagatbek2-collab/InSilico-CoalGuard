import time
import random
from coal_chemistry import calculate_base_acid_ratio
from ai_model import predict_slagging_risk, calculate_mgo_dosing

print("==================================================")
print("     InSilico: CoalGuard AI - MVP Launched       ")
print("==================================================")
print("Model Status: ACTIVE | Tracking Boiler No. 11\n")

for scan in range(1, 4):
    print(f"--- [SCAN {scan}/3] Fetching Sensor Data ---")
    temp = random.randint(1160, 1260)
    moisture = round(random.uniform(7.0, 12.0), 1)
    ba_ratio = round(random.uniform(0.2, 0.55), 2)
    
    risk = predict_slagging_risk(temp, ba_ratio, moisture)
    mgo = calculate_mgo_dosing(risk)
    
    print(f"Inputs -> Temp: {temp}°C | Moisture: {moisture}% | B/A Ratio: {ba_ratio}")
    time.sleep(0.5)
    
    if risk > 65:
        print(f"🚨 [AI ALERT] Slagging Risk: {risk}% (CRITICAL)")
        print(f"⚡ [ACTION] Injecting MgO additives: {mgo} kg/ton.\n")
    else:
        print(f"✅ [SAFE] Slagging Risk: {risk}% (STABLE)\n")
    time.sleep(1)
