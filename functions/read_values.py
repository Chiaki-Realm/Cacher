import json
from functions.json_file_name import json_file
from cache import cache

class ShowKeys:
    def read_all_keys_values():
        # with open(json_file, 'r') as file:
        #     key_values = json.load(file)
            for keys,values in cache.items():
                print(f'{keys}:\t\t{values}')

    def read_keys_only():
        print(f'Grabbing keys from cache...\nAll keys:')
        for keys in cache.keys():
            print(f"{keys}", end='\t\t')

        print('\n')