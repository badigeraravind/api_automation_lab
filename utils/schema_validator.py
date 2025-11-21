class SchemaValidationError(Exception):
    pass


def validate_schema(data, schema, path=""):
 
    if isinstance(schema, type):
        if not isinstance(data, schema):
            location = path or 'root'
            raise SchemaValidationError(
                f"Type mismatch at {location}: Expected {schema.__name__}, got {type(data).__name__}"
            )
        return 

    if isinstance(schema, dict):
        if not isinstance(data, dict):
            location = path or 'root'
            raise SchemaValidationError(
                f"Type mismatch at {location}: Expected object (dict), got {type(data).__name__}"
            )

        for key, expected_schema in schema.items():
            if key not in data:
                raise SchemaValidationError(f"Missing key '{key}' at {path}")

            validate_schema(
                data[key],
                expected_schema,
                path=f"{path}.{key}" if path else key
            )
        return

    if isinstance(schema, list):
        if not isinstance(data, list):
            location = path or 'root'
            raise SchemaValidationError(
                f"Type mismatch at {location}: Expected list, got {type(data).__name__}"
            )

        if len(schema) != 1:
            raise SchemaValidationError(
                f"Schema list at {path} must contain exactly one item representing item schema"
            )

        item_schema = schema[0]

        for idx, item in enumerate(data):
            validate_schema(
                item,
                item_schema,
                path=f"{path}[{idx}]"
            )
        return

    raise SchemaValidationError(
        location = path or 'root'
        f"Invalid schema definition at {location}: {schema}"
    )