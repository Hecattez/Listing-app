while True:
    user_action = input("Type add, show, edit, eliminate or exit: ")
    user_action = user_action.strip()

    if user_action.startswith("add"):
        name = user_action[4:]

        with open('names.txt', 'r') as file:
            names = file.readlines()

        names.append(name.capitalize() + '\n')

        with open('names.txt', 'w') as file:
            file.writelines(names)

    elif user_action.startswith("show"):
        with open('names.txt', 'r') as file:
            names = file.readlines()

        # new_names = [item.strip('\n') for item in names] >>> list_comprehension

        for index, item in enumerate(names):
            row = f"{index + 1}-{item.strip('\n')}"
            print(row)

    elif user_action.startswith("edit"):
        try:
            number = int(user_action[5:])
            print(number)
            number = number - 1

            with open('names.txt', 'r') as file:
                names = file.readlines()

            new_name = input('Enter new name: ')
            names[number] = new_name.capitalize() + '\n'

            with open('names.txt', 'w') as file:
                file.writelines(names)
        except ValueError:
            print('unrecognized command!')
            continue

    elif user_action.startswith("eliminate"):
        try:
            number = int(input('Input a number of the eliminated: '))

            with open('names.txt', 'r') as file:
                names = file.readlines()

            index = number - 1
            eliminated_name = names[index].strip('\n')
            names.pop(index)

            with open('names.txt', 'w') as file:
                file.writelines(names)
            print(f" -Player name {eliminated_name} has been eliminated-")
        except IndexError:
            print("unavailable index")
            continue

    elif 'exit' in user_action:
        break
    else:
        print('unrecognized command')

print('logged out.')