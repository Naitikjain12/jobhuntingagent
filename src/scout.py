import os
import requests
import json
from dotenv import load_dotenv

# Load the keys from the .env file immediately
load_dotenv()

ADZUNA_APP_ID = os.getenv('ADZUNA_APP_ID')
ADZUNA_APP_KEY = os.getenv('ADZUNA_APP_KEY')

def fetch_jobs(role="Python Developer", location="India"):
    """
    Connects to Adzuna API and fetches raw job data.
    """
    print(f"🕵️  Scout is looking for '{role}' jobs in '{location}'...")

    # The Base URL for Adzuna (Change 'in' to 'gb' or 'us' for other countries)
    base_url = "https://api.adzuna.com/v1/api/jobs/in/search/1"
    
    params = {
        'app_id': ADZUNA_APP_ID,
        'app_key': ADZUNA_APP_KEY,
        'results_per_page': 5,     # Let's just get 5 to start
        'what': role,              # The job title
        'where': location,         # The city/country
        'content-type': 'application/json'
    }

    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status() # Crashes if the request failed (404/500)
        
        data = response.json()
        jobs = data.get('results', [])
        
        print(f"✅ Scout found {len(jobs)} jobs.")
        return jobs

    except Exception as e:
        print(f"❌ Scout failed: {e}")
        return []

# --- TEST AREA (Only runs if you run this file directly) ---
if __name__ == "__main__":
    # Test the function
    found_jobs = fetch_jobs(role="Software Engineer", location="Bangalore")
    
    # Print the first one to see what we got
    if found_jobs:
        print("\n--- First Job Data ---")
        print(json.dumps(found_jobs[0], indent=2)) # Pretty print the JSON