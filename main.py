
import json
import sys


def parse_json(environment):

    try:
        print("Starting JSON parsing...")

        # Load common configuration
        with open("config.json", "r", encoding="utf-8") as file:
            config = json.load(file)

        # Load environment-specific configuration
        with open("environments.json", "r", encoding="utf-8") as file:
            env_config = json.load(file)

        environment = environment.upper()

        if environment not in env_config:
            raise ValueError(f"Invalid environment: {environment}")

        # Merge environment-specific configuration
        config.update(env_config[environment])

        # Add environment name
        config["environment"] = environment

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

    environment = sys.argv[1] if len(sys.argv) > 1 else "DEV"

    parse_json(environment)
