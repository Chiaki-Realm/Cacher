from cache import cache
import ast
from functions.check_dtype import check_dtype
from functions.write_cache_in_file import write_new_cache_in_file
from functions.exit_methods import Exit_Methods

esc = '\\esc'
exit = '\\exit'
class Values():
    # write_new_cache_in_file = write_new_cache_in_file()
    def create_key_value():
        print('Create new key-value pairs')
        print('type \\esc to escape')

        while True:
            new_key = input('Enter new key: ').strip()

            signal = Exit_Methods.esc_mode(new_key)
            if signal == "BACK":
                return
            
            if new_key in cache:
                print('This key already exists. Please set a unique one')
                continue
            
            new_value_raw = input(f'Enter value for key {new_key}: ').strip()
            
            signal = Exit_Methods.esc_mode(new_value_raw)

            if signal == "BACK":
                return

            new_value = check_dtype(new_value_raw)

            cache[new_key] = new_value
            write_new_cache_in_file()
            print('Written in cache')
            print(cache)
        
    def edit_key_value():
        print('Type \\esc to escape')
        entered_key = input('Enter key name: ').strip()
        
        signal = Exit_Methods.esc_mode(entered_key)
        

        if signal == 'BACK':
            return
        # else: 
        #     continue
        if entered_key not in cache:
            print(f'Key \'{entered_key}\' doesn\'t exist.')
            return

        key = entered_key
        
        print(f'Value of key:\t{cache.get(entered_key)}')
        new_entered_value = input(f'Enter new value for key {entered_key}: ').strip()
        signal = Exit_Methods.esc_mode(new_entered_value)
        if signal == 'BACK':
            return
        
        dtype = check_dtype(value=new_entered_value)
        value = dtype

        try:
            cache[key] = value
           
            write_new_cache_in_file()
        except:
            print('Error occured while editing value')

    def delete_key():
        print(f'Want to delete a key-value?\nType \'\\cancel\' to cancel deletion.')
        key_name = input('Enter key name: ').strip()

        signal = Exit_Methods.esc_mode(key_name)
        
        if signal == 'BACK':
            return
            
        if key_name not in cache:
            print('Key doesn\'t exist.')
            return
        print(f'{key_name}: {cache.get(key_name)}\t{type(cache.get(key_name))}')
        try:
            ask_user = input('Are you sure want to delete this key? (Y/N): ').strip().lower()
            if ask_user in ['y', "yes"]:
                del cache[key_name]

                write_new_cache_in_file()
                print('Key deleted successfully')
            else:
                print('User denied to delete key.')
                return
        except(SyntaxError, TypeError):
            print('Error occured')