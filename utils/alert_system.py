import json
import os
from datetime import datetime

ALERT_FILE = "alerts.json"


def send_alert(child_name, location):

    alert = {
        "child": child_name,
        "reported_location": location,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    alerts = []

    if os.path.exists(ALERT_FILE):
        with open(ALERT_FILE, "r") as f:
            alerts = json.load(f)

    alerts.append(alert)

    with open(ALERT_FILE, "w") as f:
        json.dump(alerts, f, indent=4)