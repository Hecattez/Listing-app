names = ['a', 'b', 'c']

while True:
    user_action = input("Type add, show or exit: ")
    user_action = user_action.strip()

    match user_action:
        case 'add':
            name = input("Add a name: ")
            names.append(name.capitalize())
        case 'show':
            for item in names:
                print(item)
        case 'exit':
            break

print('logged out.')