import requests
import json
from datetime import datetime

API_URL = "https://randomuser.me/api/"

def fetch_user_data():
    try:
        response = requests.get(API_URL, timeout=10)

        # Check HTTP status code
        if response.status_code == 200:
            data = response.json()
            return data
        else:
            print(f"Error: Received status code {response.status_code}")
            return None

    except requests.exceptions.RequestException as e:
        print("API request failed:", e)
        return None


def extract_user_details(data):
    user = data["results"][0]

    extracted = {
        "name": f"{user['name']['title']} {user['name']['first']} {user['name']['last']}",
        "email": user["email"],
        "country": user["location"]["country"],
        "username": user["login"]["username"]
    }
    return extracted


def save_to_file(data):
    filename = f"user_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)
    print(f"Data saved to {filename}")


def main():
    api_data = fetch_user_data()

    if api_data:
        user_details = extract_user_details(api_data)

        print("\n👤 User Details:")
        print("----------------")
        for key, value in user_details.items():
            print(f"{key.capitalize()}: {value}")

        save_to_file(api_data)
    else:
        print("Failed to fetch data.")


if __name__ == "__main__":
    main()
