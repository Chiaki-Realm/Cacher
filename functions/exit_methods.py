import sys

class Exit_Methods:
    def super_exit():
        print('Exited program successfully')
        sys.exit(0)

    def esc_mode(input_source):
        if input_source in ['\\esc', '\\cancel']:
            return "BACK"
        elif input_source == '\\exit':
            Exit_Methods.super_exit()
            return None