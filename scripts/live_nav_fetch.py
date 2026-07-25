import requests
import pandas as pd

amfi_code = 125497
url = f"https://api.mfapi.in/mf/{amfi_code}"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("API connected successfully.")
else:
    print("Failed to connect to API.")

latest_nav = data["data"][0]
print("Date :", latest_nav["date"])
print("NAV  :", latest_nav["nav"])

live_nav_df = pd.DataFrame([latest_nav])
live_nav_df.to_csv("live_nav_125497.csv", index=False)
print("CSV file saved successfully.")