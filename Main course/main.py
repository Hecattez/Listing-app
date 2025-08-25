while True:
    user_action = input("Type add, show, edit, eliminate or exit: ")
    user_action = user_action.strip()

    if 'add' in user_action:
        name = user_action[4:]

        with open('names.txt', 'r') as file:
            names = file.readlines()

        names.append(name.capitalize())

        with open('names.txt', 'w') as file:
            file.writelines(names)
    elif 'show' in user_action:
        with open('names.txt', 'r') as file:
            names = file.readlines()

        # new_names = [item.strip('\n') for item in names] >>> list_comprehension

        for index, item in enumerate(names):
            row = f"{index + 1}-{item.strip('\n')}"
            print(row)
    elif 'edit' in user_action:
        number = int(input('Input a number: '))
        number = number - 1

        with open('names.txt', 'r') as file:
            names = file.readlines()

        new_name = input('Enter new name: ')
        names[number] = new_name + '\n'

        with open('names.txt', 'w') as file:
            file.writelines(names)
    elif 'eliminate' in user_action:
        number = int(input('Input a number of the eliminated: '))

        with open('names.txt', 'r') as file:
            names = file.readlines()

        index = number - 1
        eliminated_name = names[index].strip('\n')
        names.pop(index)

        with open('names.txt', 'w') as file:
            file.writelines(names)
        print(f" -Player name {eliminated_name} has been eliminated-")
    elif 'exit' in user_action:
        break
    else:
        print('unrecognized command')

print('logged out.')