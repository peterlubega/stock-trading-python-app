import requests
import os
import csv
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()

POLYGON_API_KEY = os.getenv("POLYGON_API_KEY") 

print(POLYGON_API_KEY)

url = f'https://api.massive.com/v3/reference/dividends?apiKey={POLYGON_API_KEY}'

response = requests.get(url)
data = response.json()

print(data)

# Create downloads folder if it doesn't exist
downloads_folder = "downloads"
os.makedirs(downloads_folder, exist_ok=True)

# Generate filename with date appended
date_str = datetime.now().strftime("%Y-%m-%d")
csv_filename = os.path.join(downloads_folder, f"polygon_{date_str}.csv")

# Write data to CSV
if isinstance(data, dict):
    # If data is a dictionary, check for common structures
    if 'results' in data:
        # Polygon API typically returns data in 'results' key
        rows = data['results']
        if rows and isinstance(rows, list) and len(rows) > 0:
            # Get fieldnames from first row
            fieldnames = rows[0].keys()
            with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(rows)
            print(f"Data written to {csv_filename}")
        else:
            # If results is empty or not a list, write the whole dict
            with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=data.keys())
                writer.writeheader()
                writer.writerow(data)
            print(f"Data written to {csv_filename}")
    else:
        # If it's a dict but no 'results' key, write the dict itself
        with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=data.keys())
            writer.writeheader()
            writer.writerow(data)
        print(f"Data written to {csv_filename}")
elif isinstance(data, list):
    # If data is a list, write each item as a row
    if len(data) > 0:
        fieldnames = data[0].keys() if isinstance(data[0], dict) else None
        if fieldnames:
            with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(data)
            print(f"Data written to {csv_filename}")
        else:
            print("Unable to determine CSV structure from data")
    else:
        print("Data is an empty list")
else:
    print(f"Data type {type(data)} not supported for CSV writing")