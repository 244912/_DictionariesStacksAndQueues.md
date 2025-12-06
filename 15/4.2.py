# Program zarządza kolejką plików do drukowania, używając biblioteki queue.

import queue

files_to_print = queue.Queue()

while True:
    print('\n1. Add file to print')
    print('2. Print file')
    print('0. Quit')
    
    menu = input('Select an option: ')

    if menu == '1':
        file_name = input('Enter file name to print: ')
        files_to_print.put(file_name)
        print("File added.")

    elif menu == '2':
        if not files_to_print.empty():
            file_to_print = files_to_print.get()
            print(f'File {file_to_print} is currently being printed. Please wait!')
        else:
            print('No files to print.')

    elif menu == '0':
        break
    
    else:
        print("Unknown option.")