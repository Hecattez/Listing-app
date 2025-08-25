while True:
    user_action = input("Type add, show, edit, complete or exit: ")
    user_action = user_action.strip()

    match user_action:
        case 'add':
            name = input("Add a name: ") + '\n'

            file = open('names.txt', 'r')
            names = file.readlines()
            file.close()

            names.append(name.capitalize())

            file = open('names.txt', 'w')
            file.writelines(names)
            file.close()
        case 'show':
            file = open('names.txt', 'r')
            names = file.readlines()
            file.close()

            for index, item in enumerate(names):
                row = f"{index + 1}-{item.capitalize()}"
                print(row)
        case 'edit':
            file = open('names.txt', 'r')
            names = file.readlines()
            file.close()

            number = int(input('Input a number: '))
            number = number - 1
            new_name = input('Enter new name: ')
            names[number] = new_name
        case 'complete':
            file = open('names.txt', 'r')
            names = file.readlines()
            file.close()

            number = int(input('Input a number of the eliminated: '))
            names.pop(number - 1)
        case 'exit':
            break

print('logged out.')