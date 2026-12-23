"""
validate_json.py - Validate a JSON file against a JSON Schema (draft-07).

Usage
    python validate_json.py        # validates config.json against schema.json

Exit codes: 0 = valid, 1 = invalid JSON / invalid schema / any other error.
Requires the `jsonschema` package (see requirements.txt).
"""

import json
import sys
from jsonschema import validate, ValidationError, SchemaError


def validate_json(json_file, schema_file):
    """
    Function Name : validate_json
    Purpose       : Validate JSON against the provided JSON Schema.
    """

    try:
        print("Starting custom JSON schema validation - Version 2.0")

        # Read the JSON document to be validated
        with open(json_file, "r", encoding="utf-8") as file:
            json_data = json.load(file)

        # Read Schema file
        with open(schema_file, "r", encoding="utf-8") as file:
            schema_data = json.load(file)

        # Raises ValidationError if the data breaks the schema rules
        validate(instance=json_data, schema=schema_data)

        print("SUCCESS: JSON validation completed successfully")
        return True

    # Data does not match the schema (e.g. missing required key, wrong type)
    except ValidationError as error:
        print(f"FAILED: JSON validation error: {error.message}")
        return False

    # The schema file itself is malformed
    except SchemaError as error:
        print(f"FAILED: Invalid JSON Schema: {error.message}")
        return False

    # Anything else: missing file, unparsable JSON, etc.
    except Exception as error:
        print(f"FAILED: {error}")
        return False


if __name__ == "__main__":
    # A non-zero exit code makes the GitHub Actions step (and job) fail
    if not validate_json("config.json", "schema.json"):
        sys.exit(1)