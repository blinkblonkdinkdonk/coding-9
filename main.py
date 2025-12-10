from tkinter import *

window= Tk()
window.title("Event handler")
window.geometry("100x100")

def handle_keypress(event):
    print(event.char)

window.bind('<Key>', handle_keypress)

def handle_click():
    print("\nThe button was clciked")

button = Button(text="Click me!", command= handle_click)
button.pack()

window.mainloop()