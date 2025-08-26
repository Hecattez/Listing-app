import functions
import PySimpleGUI as sg

label = sg.Text("Enter a name")
input_box = sg.InputText(tooltip="Enter a name", key='name')
add_button = sg.Button("Add")
list_box = sg.Listbox(values=functions.get_names(), key='clicking',
                      enable_events=True, size=(45, 10))
edit_button = sg.Button("Edit")

window = sg.Window('Excommunicados',
                   layout=[[label], [input_box], [add_button],
                           [list_box, edit_button]],
                   font=('Helvetica', 20))

while True:
    event, value = window.read()
    print(event)
    print(value)
    match event:
        case "Add":
            names = functions.get_names()
            new_name = value['name'] + "\n"
            names.append(new_name)
            functions.write_names(names)

            window['clicking'].update(values=names)
        case "Edit":
            name_to_edit = value['clicking'][0]
            new_name = value['name']

            names = functions.get_names()
            index = names.index(name_to_edit)
            names[index] = new_name + "\n"
            functions.write_names(names)

            window['clicking'].update(values=names)
        case "clicking":
            window['name'].update(value=value['clicking'][0])

        case sg.WIN_CLOSED:
            break

window.close()
