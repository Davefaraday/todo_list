import Function

import FreeSimpleGUI as fs
import time

fs.theme('Black')
clock = fs.Text('', key='clock')
label = fs.Text('Type in a Todo')
input_box = fs.InputText(tooltip='Enter To do', key='todo')
add_button = fs.Button('Add')
edit_button = fs.Button('Edit')
list_box = fs.Listbox(values=Function.get_todo(), key='todos', enable_events=True, size=[45, 10])
complete_button = fs.Button('Complete')
exit_button = fs.Button('Exit')

window = fs.Window('My To Do List',
                   layout=[[clock],
                           [label],
                           [input_box,add_button],
                           [list_box, edit_button, complete_button],
                           [exit_button]],
                                            font=('helvetica', 20),  )

while True:
    event, values = window.read(timeout=200)
    window['clock'].update(value=time.strftime('%b %d, %Y %H: %M: %S'))
    match event:
        case 'Add':
            todos = Function.get_todo()
            new_todo = values['todo']
            todos.append(new_todo)
            Function.write_todos(todos)
            window['todos'].update(values=todos)

        case 'Edit':
            try:
                todo_to_edit = values['todos'][0]
                new_todo = values['todo']

                todos = Function.get_todo()
                index = todos.index(todo_to_edit)
                todos[index] = new_todo
                Function.write_todos(todos)
                window['todos'].update(values=todos)
            except IndexError:
                fs.popup('Please select an item first', font=('helvetica', 20))

        case 'Complete':
            try:
                todo_to_complete = values['todos'][0]
                todos = Function.get_todo()
                todos.remove(todo_to_complete)
                Function.write_todos(todos)
                window['todos'].update(values=todos)
                window['todo'].update(value='')
            except IndexError:
                fs.popup('Please select an item first', font=('helvetica', 20))

        case 'Exit':
            break

        case 'todos':
            window['todo'].update(value=values['todos'][0])



        case fs.WIN_CLOSED:
            break


window.close()