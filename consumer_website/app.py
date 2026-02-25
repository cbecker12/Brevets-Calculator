import requests
import sys

def fetch_and_display(endpoint, params=None, format='json'):
    """Fetch data from the specified endpoint and display it."""
    url = f"http://localhost:5001/{endpoint}/{format}"
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        if format == 'json':
            print(response.json())
        elif format == 'csv':
            print(response.text)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data from {url}: {e}")

def main():
    print("Select an option:")
    print("1. List all open and close times")
    print("2. List open times only")
    print("3. List close times only")
    choice = input("Enter your choice (1/2/3): ")

    format = input("Enter format (json/csv, default=json): ") or 'json'
    top_k = input("Enter top-k (optional): ")
    params = {"top": int(top_k)} if top_k.isdigit() else None

    if choice == '1':
        fetch_and_display("listAll", params=params, format=format)
    elif choice == '2':
        fetch_and_display("listOpenOnly", params=params, format=format)
    elif choice == '3':
        fetch_and_display("listCloseOnly", params=params, format=format)
    else:
        print("Invalid choice. Exiting.")

if __name__ == "__main__":
    main()