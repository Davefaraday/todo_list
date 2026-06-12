import FreeSimpleGUI as fs


label1 = fs.Text('Select files to compress')
input1 = fs.Input()
choose_button = fs.FilesBrowse('Choose files')

label2 = fs.Text('Select destination folder')
input2 = fs.Input()
choose_button2 = fs.FolderBrowse('Choose folder')

add_button = fs.Button('Compress')

window = fs.Window('Compress Files',
                   layout=[[label1,input1,choose_button],
                                             [label2,input2,choose_button2],[add_button]])
window.read()
window.close()