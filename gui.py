import Function

import FreeSimpleGUI as fs

label = fs.Text('Type in a Todo')
input_box = fs.InputText(tooltip='Enter To do', key='todo')
add_button = fs.Button('Add')
edit_button = fs.Button('Edit')
list_box = fs.Listbox(values=Function.get_todo(), key='todos', enable_events=True, size=[45, 10])

window = fs.Window('My To Do List',
                   layout=[[label],[input_box,add_button],[list_box, edit_button]],
                                            font=('hetrts', 20),  )

while True:
    event, values = window.read()
    print(1,event)
    print(2, values)
    match event:
        case 'Add':
            todos = Function.get_todo()
            new_todo = values['todo']
            todos.append(new_todo)
            Function.write_todos(todos)
            window['todos'].update(values=todos)

        case 'Edit':
            todo_to_edit = values['todos'][0]
            new_todo = values['todo']

            todos = Function.get_todo()
            index = todos.index(todo_to_edit)
            todos[index] = new_todo
            Function.write_todos(todos)
            window['todos'].update(values=todos)
        case 'todos':
            window['todo'].update(value=values['todos'][0])



        case fs.WIN_CLOSED:
            break


window.close()