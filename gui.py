import Function

import FreeSimpleGUI as fs

label = fs.Text('Type in a Todo')
input_box = fs.InputText(tooltip='Enter To do', key='todo')
add_button = fs.Button('Add')

window = fs.Window('My To Do List', layout=[[label,input_box,add_button]], font=('hetrts', 20))

while True:
    event, values = window.read()
    print(event)
    print(values)
    match event:
        case 'Add':
            todos = Function.get_todo()
            new_todo = values['todo']
            todos.append(new_todo)
            Function.write_todos(todos)
        case fs.WIN_CLOSED:
            break


window.close()