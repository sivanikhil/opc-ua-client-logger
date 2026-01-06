from opcua import Client
import pandas as pd
import time
import os
from datetime import datetime, timezone

OPC_SERVER_URL = "opc.tcp://localhost:4840"
OUTPUT_DIR = "../output_logs"

os.makedirs(OUTPUT_DIR, exist_ok=True)

client = Client(OPC_SERVER_URL)
client.connect()
print("Connected to OPC UA Server")

# 🔹 BROWSE SERVER TO GET TAGS
objects = client.get_objects_node()
myobj = objects.get_child(["2:MySimulation"])
tag_nodes = myobj.get_children()

tag_names = [node.get_browse_name().Name for node in tag_nodes]

print("Detected Tags:", tag_names)

try:
    while True:
        now = datetime.now()
        hour_key = now.strftime("%Y-%m-%d_%H")
        csv_file = f"{OUTPUT_DIR}/OPC_Log_{hour_key}.csv"

        if not os.path.exists(csv_file):
            columns = ["Timestamp", "EpochTimeUTC"] + tag_names
            pd.DataFrame(columns=columns).to_csv(csv_file, index=False)

        row = {
            "Timestamp": now.strftime("%Y-%m-%d %H:%M:%S"),
            "EpochTimeUTC": int(datetime.now(timezone.utc).timestamp())
        }

        for node in tag_nodes:
            name = node.get_browse_name().Name
            row[name] = node.get_value()

        pd.DataFrame([row]).to_csv(csv_file, mode="a", header=False, index=False)

        print("Logged:", row)
        time.sleep(60)

except KeyboardInterrupt:
    print("Client stopped")

finally:
    client.disconnect()
