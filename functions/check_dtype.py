import ast

def check_dtype(value):
    bool_map = {
        'true': True,
        'false': False,
        'null': None
    }
    try:
        if value.lower() in bool_map:
            filtered_value = bool_map[value.lower()]
        else:
            filtered_value = ast.literal_eval(value)
    except (ValueError, SyntaxError):
        filtered_value = value

    return filtered_value
