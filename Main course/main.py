def get_names(filepath ='names.txt'):
    """ Read names list in a txt file
    and returns the list.
    """
    with open(filepath, 'r') as file_local:
        names_local = file_local.readlines()
    return names_local


def write_names(names_local, filepath='names.txt'):
    """ Write names list in the txt file."""
    with open(filepath, 'w') as file:
        file.writelines(names_local)


while True:
    user_action = input("Type add, show, edit, eliminate or exit: ")
    user_action = user_action.strip()

    if user_action.startswith("add"):
        name = user_action[4:]

        names = get_names()

        names.append(name.capitalize() + '\n')

        write_names(names)

    elif user_action.startswith("show"):
        names = get_names()

        # new_names = [item.strip('\n') for item in names] >>> list_comprehension

        for index, item in enumerate(names):
            row = f"{index + 1}-{item.strip('\n')}"
            print(row)

    elif user_action.startswith("edit"):
        try:
            number = int(user_action[5:])
            print(number)
            number = number - 1

            names = get_names()

            new_name = input('Enter new name: ')
            names[number] = new_name.capitalize() + '\n'

            write_names(names)
        except ValueError:
            print('unrecognized command!')
            continue

    elif user_action.startswith("eliminate"):
        try:
            number = int(input('Input a number of the eliminated: '))

            names = get_names()

            index = number - 1
            eliminated_name = names[index].strip('\n')
            names.pop(index)

            write_names(names)
            print(f" -Player name {eliminated_name} has been eliminated-")
        except IndexError:
            print("unavailable index")
            continue

    elif 'exit' in user_action:
        break
    else:
        print('unrecognized command')

print('logged out.')