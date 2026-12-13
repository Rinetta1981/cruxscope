
import json
import re

TEXT_FIELDS = ['reconstruction_a', 'reconstruction_b', 'warrant_a', 'warrant_b', 'candidate_crux', 'centrality_rationale', 'substantive_objection', 'assessment_rationale', 'remaining_uncertainty']

EXPECTED = set(TEXT_FIELDS) | {"target_support"}

def reject_duplicates(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key: " + key)
        result[key] = value
    return result

def reject_constant(value):
    raise ValueError("Invalid JSON constant: " + value)

def parse_response(raw):

    stripped = raw.strip()

    def decode(text):
        return json.loads(
            text,
            object_pairs_hook=reject_duplicates,
            parse_constant=reject_constant
        )

    strict_json = False
    normalized = False

    try:
        data = decode(stripped)
        strict_json = True

    except (ValueError, TypeError):

        fence = re.fullmatch(
            r"```(?:json)?(.*?)```",
            stripped,
            flags=re.IGNORECASE | re.DOTALL
        )

        if fence is None:
            return {
                "strict_json": False,
                "normalized": False,
                "json_valid": False,
                "schema_valid": False,
                "parsed_response": None,
                "error": "Invalid JSON"
            }

        try:
            data = decode(fence.group(1))
            normalized = True

        except (ValueError, TypeError) as error:
            return {
                "strict_json": False,
                "normalized": False,
                "json_valid": False,
                "schema_valid": False,
                "parsed_response": None,
                "error": str(error)
            }

    errors = []

    if not isinstance(data, dict):
        errors.append("Response is not a JSON object")

    else:
        if set(data) != EXPECTED:
            errors.append("Incorrect response keys")

        for key in TEXT_FIELDS:
            value = data.get(key)

            if not isinstance(value, str) or not value.strip():
                errors.append("Invalid text field: " + key)

        rating = data.get("target_support")

        if rating is not None:
            if type(rating) is not int or not 0 <= rating <= 4:
                errors.append("Invalid target_support")

    return {
        "strict_json": strict_json,
        "normalized": normalized,
        "json_valid": True,
        "schema_valid": not errors,
        "parsed_response": data,
        "error": "; ".join(errors) if errors else None
    }
