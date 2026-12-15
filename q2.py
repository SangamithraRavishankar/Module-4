def merge(dict1, dict2):
    return {**dict1, **dict2}


dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}

merged_dict = merge(dict1, dict2)
print("Merged Dictionary:", merged_dict)
