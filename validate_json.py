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

        # Read JSON file
        with open(json_file, "r", encoding="utf-8") as file:
            json_data = json.load(file)

        # Read Schema file
        with open(schema_file, "r", encoding="utf-8") as file:
            schema_data = json.load(file)

        # Validate JSON against Schema
        validate(instance=json_data, schema=schema_data)

        print("SUCCESS: JSON validation completed successfully")
        return True

    except ValidationError as error:
        print(f"FAILED: JSON validation error: {error.message}")
        return False

    except SchemaError as error:
        print(f"FAILED: Invalid JSON Schema: {error.message}")
        return False

    except Exception as error:
        print(f"FAILED: {error}")
        return False


if __name__ == "__main__":
    if not validate_json("config.json", "schema.json"):
        sys.exit(1)