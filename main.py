"""
main.py - Load and merge environment-specific configuration.

What it does
    1. Reads the common settings from  config.json
    2. Reads per-environment settings from  environments.json  (DEV / QA / PROD)
    3. Merges the selected environment into the common settings
    4. Prints the project, database and job details

Usage
    python main.py            # defaults to DEV
    python main.py QA         # environment name is case-insensitive
    python main.py prod

Exit codes
    0  success
    1  any error (missing file, bad JSON, unknown environment, missing key)

Both JSON files are opened with relative paths, so run the script from the
repository root (this is also what the GitHub Actions workflows do).
"""

import json
import sys


def parse_json(environment):
    """Load config.json + environments.json, merge them and print the result.

    Args:
        environment: DEV, QA or PROD (any letter case).

    Exits the process with status 1 on any failure so a CI step fails visibly.
    """

    try:
        print("Starting JSON parsing...")

        # Load common configuration (project name, version, jobs list)
        with open("config.json", "r", encoding="utf-8") as file:
            config = json.load(file)

        # Load environment-specific configuration (database settings per env)
        with open("environments.json", "r", encoding="utf-8") as file:
            env_config = json.load(file)

        environment = environment.upper()

        # Fail early with a clear message for unknown environments
        if environment not in env_config:
            raise ValueError(f"Invalid environment: {environment}")

        # Merge environment-specific configuration (adds the "database" key)
        config.update(env_config[environment])

        # Remember which environment we resolved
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
        # Catch-all: print the reason and return a non-zero exit code to CI
        print(f"Error parsing JSON: {e}")
        sys.exit(1)


if __name__ == "__main__":

    # First CLI argument selects the environment; default is DEV
    environment = sys.argv[1] if len(sys.argv) > 1 else "DEV"

    parse_json(environment)
