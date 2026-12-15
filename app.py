import os
import time
from datetime import datetime

env_mode = os.getenv("APP_ENV", "development")

print("==============================")
print(f"   DOCKER APP [{env_mode.upper()}]")
print("==============================")

while True:
    if env_mode == "production":
        print(f"[PROD] Healthy | {datetime.now().isoformat()}")
    else:
        print(f"[DEV] Debug mode active | Hello! | {datetime.now()}")
    time.sleep(5)
