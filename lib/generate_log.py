
from datetime import datetime
import requests


def generate_log(data):
    # Validate input
    if not isinstance(data, list):
        raise ValueError("Input must be a list.")

    # Generate today's filename
    today = datetime.now().strftime("%Y%m%d")
    filename = f"log_{today}.txt"

    # Write entries to the file
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # Print confirmation
    print(f"Log file created successfully: {filename}")

    return filename


def fetch_data():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=10
    )
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    try:
        post = fetch_data()

        log_data = [
            f"Post title: {post.get('title', 'No title found')}",
            f"Post body: {post.get('body', 'No body found')}"
        ]

        generate_log(log_data)

    except requests.RequestException as error:
        print(f"Error fetching data: {error}")
