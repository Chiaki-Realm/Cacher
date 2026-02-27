import os
import json
from cache import cache
from functions import json_file_name 

def check_json():

    json_file = json_file_name.json_file
    if not os.path.exists(json_file):
        with open(json_file, 'w') as file:
            json.dump(cache, file, indent=4)
            print('JSON file created')