import json
from cache import cache
from functions.json_file_name import json_file

def sync_cache_with_json():
    # global cache
    with open(json_file, 'r') as file:
        data = json.load(file)
        cache.clear()
        cache.update(data)
        print('Cache synced successfully')