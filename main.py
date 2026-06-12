import Function
import time

now = time.strftime('%b %d, %Y %H: %M: %S')
print('the time is below')
print(now)
print('it is currently', now)

while True:
    user_input = input("Type add, show, edit, complete or exit: ")
    user_input = user_input.strip()

    if user_input.startswith('add'):
        todo = user_input[4:] + '\n'

        todos = Function.get_todo()

        todos.append(todo)

        Function.write_todos(todos)


    elif user_input.startswith('show'):
        todos = Function.get_todo()

        for index, item in enumerate(todos):
            item = item.strip('\n')
            item = item.title()
            print(f"{index + 1}-{item}")

    elif user_input.startswith('edit'):
        try:
            number = int(user_input[5:])
            print(number)
        except ValueError:
            print("Your command is not valid.")
            continue

        number = number - 1

        todos = Function.get_todo()

        new_todo = input("Enter new todo: ")
        todos[number] = new_todo + '\n'

        Function.write_todos(todos)

    elif user_input.startswith('complete'):
        try:
            number = int(user_input[9:])

            todos = Function.get_todo()
            index = number - 1
            todo_to_remove = todos[index].strip('\n')
            todos.pop(index)

            Function.write_todos(todos)

            message = f"Todo {todo_to_remove} was removed from the list."
            print(message)
        except IndexError:
            print("There is no item with that number.")
            continue

    elif user_input.startswith('exit'):
            break

    else:
        print('Invalid command')

print("Goodbye")



