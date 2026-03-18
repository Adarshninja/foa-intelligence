import os
import json
import pandas as pd

def save_output(data, out_dir):
    os.makedirs(out_dir, exist_ok=True)

      # JSON
    json_path = os.path.join(out_dir, "foa.json")
    with open(json_path, "w") as f:
        json.dump(data, f, indent=4)

# CSV
    df = pd.DataFrame([data])
    csv_path = os.path.join(out_dir, "foa.csv")
    df.to_csv(csv_path, index=False)