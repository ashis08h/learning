def flattened_dict(d, parent_key="", sep="."):
    """Flatten a nested dict, joining nested keys with sep."""
    items = {}
    for key, value in d.items():
        new_key = parent_key + sep + key if parent_key else key
        if isinstance(value, dict):
            # recursively flatten
            items.update(flattened_dict(value, new_key, sep=sep))
        else:
            items[new_key] = value
    return items


nested_dict = {'a': 1, 'b': {'c': 2, 'd': {'e': 3, 'f': 4}}, 'g': 5}
print(flattened_dict(nested_dict))