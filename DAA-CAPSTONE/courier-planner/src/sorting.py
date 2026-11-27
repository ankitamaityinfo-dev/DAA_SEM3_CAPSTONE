from datetime import datetime
def _parse_deadline(p):
    return datetime.strptime(p["deadline"], "%Y-%m-%d %H:%M")

def _sort_key(p):
    return (-p["priority"], _parse_deadline(p), p["id"])

def merge_sort(parcels):
    if len(parcels) <= 1:
        return list(parcels)
    mid = len(parcels) // 2
    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])
    return _merge(left, right)

def _merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if _sort_key(left[i]) <= _sort_key(right[j]):
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def sort_parcels(parcels):
    return merge_sort(parcels)