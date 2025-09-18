import FreeSimpleGUI as sg
import functions

label = sg.Text("type in a todo")
input_box = sg.InputText(tooltip="enter todo")
add_button = sg.Button("Add")
remove_button = sg.Button("Remove")

window = sg.Window("My to-do app",layout = [[label],[input_box,add_button]])
window.read()
window.close()

