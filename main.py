import sys
import os
from functions.create_values import Values
from functions import check_json
from cache import cache
import json
from functions.sync_to_cache import sync_cache_with_json
from functions.read_values import ShowKeys
from functions.exit_methods import Exit_Methods
from functions.read_help import read_help
from info import Info

create_new_key_value = Values.create_key_value
edit_key_value = Values.edit_key_value
delete_key = Values.delete_key

check_json = check_json.check_json

read_all_keys_values = ShowKeys.read_all_keys_values
show_keys = ShowKeys.read_keys_only

super_exit = Exit_Methods.super_exit

class App():
    def main():
        check_json()
        sync_cache_with_json()
        print(f'Welcome to {Info.PROJECT_NAME.upper()}\n')
        state = True
        print('type \\exit to escape')

        while state:
            user_input = input('Enter command (type \'help\' for help): ').strip()

            match user_input:
                case '\\exit':
                    state = False
                    super_exit()
                case 'version':
                    print(f'version {Info.VERSION}\nCheck latest updates on our official github repo: https:\\\\localhost:3000')
                case 'new-key':
                    create_new_key_value()
                case 'show-key-values':
                    read_all_keys_values()
                case 'show-keys':
                    show_keys()
                case 'edit-key':
                    edit_key_value()
                case 'del-key':
                    delete_key()
                case 'help':
                    read_help()
                case _:
                    print('Please enter a valid command')

    
Main = App.main
Main()