dict1 = {'a': 10, 'b': 20}
dict2 = {'b': 30, 'c': 40}

def merge(d1, d2):
    return {**d1, **d2}

merged = merge(dict1, dict2)
print("Dictionary 1:", dict1)
print("Dictionary 2:", dict2)
print("Merged Dictionary:", merged)
