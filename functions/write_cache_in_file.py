from json import dump
from cache import cache
from functions.json_file_name import json_file

def write_new_cache_in_file():
    with open(json_file, 'w') as file:
        dump(cache, file, indent=4)