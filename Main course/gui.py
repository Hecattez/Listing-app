import functions
import PySimpleGUI as sg
import time

sg.theme("DarkPurple3")

clock = sg.Text('', key='clock')
label = sg.Text("Enter a name")
input_box = sg.InputText(tooltip="Enter a name", key='name')
add_button = sg.Button("Add")
list_box = sg.Listbox(values=functions.get_names(), key='clicking',
                      enable_events=True, size=(44, 5))
edit_button = sg.Button("Edit")
eliminated_button = sg.Button("Eliminate")
exit_button = sg.Button("Exit")

layout = [
    [clock], [label], [input_box, add_button],
    [list_box, edit_button, eliminated_button],
    [exit_button]
]

window = sg.Window('Excommunicados', layout, font=('Helvetica', 12))

while True:
    event, value = window.read(timeout=1000)
    window['clock'].update(value=time.strftime("%b %d, %Y %H:%M:%S"))
    match event:
        case "Add":
            names = functions.get_names()
            new_name = value['name'] + "\n"
            names.append(new_name)
            functions.write_names(names)

            window['clicking'].update(values=names)
            window['name'].update(value='')

        case "Edit":
            try:
                name_to_edit = value['clicking'][0]
                new_name = value['name']

                names = functions.get_names()
                index = names.index(name_to_edit)
                names[index] = new_name + "\n"
                functions.write_names(names)

                window['clicking'].update(values=names)
            except IndexError:
                sg.popup('Please select a name!', font=("Helvetica", 12))

        case "clicking":
            window['name'].update(value=value['clicking'][0])

        case "Eliminate":
            try:
                el_name = value['clicking'][0]
                names = functions.get_names()
                names.remove(el_name)
                functions.write_names(names)

                window['name'].update(value='')
                window['clicking'].update(values=names)
            except IndexError:
                sg.popup('Please select a name!', font=("Helvetica", 12))

        case "Exit" | sg.WIN_CLOSED:
            break

window.close()
