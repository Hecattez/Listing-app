names = ['ahmad', 'bagus', 'ikmal']

while True:
    user_action = input("Type add, show, edit or exit: ")
    user_action = user_action.strip()

    match user_action:
        case 'add':
            name = input("Add a name: ")
            names.append(name.capitalize())
        case 'show':
            for item in (names):
                print(item.capitalize())
        case 'edit':
            number = int(input('Input a number: '))
            number = number - 1
            new_name = input('Enter new name: ')
            names[number] = new_name
        case 'exit':
            break

print('logged out.')