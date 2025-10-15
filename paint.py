from tkinter import*
from tkinter.colorchooser import askcolor

def_pensize = 5
def_pencolor = 'black'
eraser_on = False
old_x = None
old_y = None

window = Tk()
window.geometry('500x500')
window.title('paint')

def use_pen():
    global eraser_on
    eraser_on = False
    line_width = max(5, s1.get())

def use_eraser():
    global eraser_on
    eraser_on = True
    
def choose_color():
    global def_pencolor, eraser_on
    eraser_on = False 
    color = askcolor(color=def_pencolor)[1]
    if color:
        def_pencolor = color

def change_size(value):
    global def_pensize
    def_pensize = int(value)

def paint(event):
    global old_x, old_y
    line_width = s1.get()
    paint_color = 'white' if eraser_on else def_pencolor
    if old_x and old_y:
        c.create_line(old_x, old_y, event.x, event.y, width = line_width, fill = paint_color, capstyle = ROUND, smooth = TRUE, splinesteps = 36)
    old_x = event.x
    old_y = event.y    

def reset(event):
    global old_x, old_y
    old_x, old_y = None, None


b1 = Button(window, text = 'pen', bd = 5, command = use_pen)
b1.grid(row = 0, column = 0)
b2 = Button(window, text = 'color', bd = 5, command = choose_color)
b2.grid(row = 0, column = 1)
b3 = Button(window, text = 'eraser', bd = 5, command = use_eraser)
b3.grid(row = 0, column = 2)
s1 = Scale(window, from_=1, to=10, orient=HORIZONTAL)
s1.set(def_pensize)
s1.grid(row = 0, column = 3)
c = Canvas(window, bg = 'white', width = 800, height = 600)
c.grid(row = 1, columnspan = 4)
c.bind('<B1-Motion>', paint)
c.bind('<ButtonRelease-1>', reset)

window.mainloop()