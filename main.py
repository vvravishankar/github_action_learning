import json
import sys


def parse_json(file_path):
    try:
        print("Starting JSON parsing...")

        with open(file_path, "r", encoding="utf-8") as file:
            config = json.load(file)

        print("JSON parsed successfully!")

        print(f"Project Name: {config['project_name']}")
        print(f"Environment: {config['environment']}")
        print(f"Version: {config['version']}")

        print("\nDatabase Details:")
        print(f"Host: {config['database']['host']}")
        print(f"Port: {config['database']['port']}")
        print(f"Database: {config['database']['name']}")

        print("\nJob Details:")

        for job in config["jobs"]:
            print(f"Job ID: {job['job_id']}")
            print(f"Job Name: {job['job_name']}")
            print(f"Enabled: {job['enabled']}")
            print("----------------------")

    except Exception as e:
        print(f"Error parsing JSON: {e}")
        sys.exit(1)


if __name__ == "__main__":
    parse_json("config.json")