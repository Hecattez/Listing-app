# from functions import get_names, write_names, obj3...
import functions
import time

today_time = time.strftime("%b %d, %Y %H:%M:%S")
print(today_time)

while True:
    user_action = input("Type add, show, edit, eliminate or exit: ")
    user_action = user_action.strip()

    if user_action.startswith("add"):
        name = user_action[4:]

        names = functions.get_names()

        names.append(name.capitalize() + '\n')

        functions.write_names(names)

    elif user_action.startswith("show"):
        names = functions.get_names()

        # new_names = [item.strip('\n') for item in names] >>> list_comprehension

        for index, item in enumerate(names):
            row = f"{index + 1}-{item.strip('\n')}"
            print(row)

    elif user_action.startswith("edit"):
        try:
            number = int(user_action[5:])
            print(number)
            number = number - 1

            names = functions.get_names()

            new_name = input('Enter new name: ')
            names[number] = new_name.capitalize() + '\n'

            functions.write_names(names)
        except ValueError:
            print('unrecognized command!')
            continue

    elif user_action.startswith("eliminate"):
        try:
            number = int(input('Input a number of the eliminated: '))

            names = functions.get_names()

            index = number - 1
            eliminated_name = names[index].strip('\n')
            names.pop(index)

            functions.write_names(names)
            print(f" -Player name {eliminated_name} has been eliminated-")
        except IndexError:
            print("unavailable index")
            continue

    elif 'exit' in user_action:
        break
    else:
        print('unrecognized command')

print('logged out.')