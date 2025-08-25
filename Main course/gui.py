import functions
import PySimpleGUI as sg

label = sg.Text("Enter a name")
input_box = sg.InputText(tooltip="Enter a name", key='name')
add_button = sg.Button("Add")

window = sg.Window('Excommunicados',
                   layout=[[label], [input_box], [add_button]],
                   font=('Helvetica', 20))

while True:
    event, value = window.read()
    print(event, value)
    match event:
        case "Add":
            names = functions.get_names()
            new_name = value['name'] + "\n"
            names.append(new_name)
            functions.write_names(names)
        case sg.WIN_CLOSED:
            break

window.close()
