import Function

import FreeSimpleGUI as fs

label = fs.Text('Type in a Todo')
input_box = fs.InputText(tooltip='Enter To do')
add_button = fs.Button('Add')

window = fs.Window('My To Do List', layout=[[label,input_box,add_button]])
window.read()
window.close()