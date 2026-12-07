"""Build and query a reusable hash-based index for unique IDs."""
def build_index(records):
    return dict(records)


def indexed_search(index, record_id):
    return index.get(record_id)
