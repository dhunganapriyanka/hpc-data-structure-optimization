"""Find a scientific record by scanning a list."""
def linear_search(records, record_id):
    for key, value in records:
        if key == record_id:
            return value
    return None
