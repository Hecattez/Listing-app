import functions
import PySimpleGUI as sg

label = sg.Text("Enter a name")
input_box = sg.InputText(tooltip="Enter a name")
add_button = sg.Button("Add")

window = sg.Window('Excommunicados', layout=[[label], [input_box], [add_button]])
window.read()
window.close()
