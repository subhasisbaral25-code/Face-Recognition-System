import tkinter as tk
from tkinter import * # to use fill=BOTH in pack
window=tk.Tk()# Creating a Window
window.title("Graphical User Interface")

#label and text
#grid
l1=tk.Label(window,text="Name",font=("Arial",20)) # creating a label
#l1.grid(column=0,row=0) # Display the label

#pack uses only row
#l1.pack()

#place uses coordinates x and y respectively
l1.place(x=5,y=0)
#text field/user input
t1=tk.Entry(window,width=30,bd=5)
#t1.grid(column=1,row=0)
#t1.pack(fill=BOTH)
t1.place(x=150,y=5)

#label and text
l1=tk.Label(window,text="Address",font=("Arial",20))
l1.place(x=5,y=50)
t1=tk.Entry(window,width=30,bd=5)
t1.place(x=150,y=55)

l1=tk.Label(window,text="Age",font=("Arial",20))
l1.place(x=5,y=100)
t1=tk.Entry(window,width=30,bd=5)
t1.place(x=150,y=105)

#combobox(drop-down list)
l1=tk.Label(window,text="Country",font=("Arial",20))
l1.place(x=5,y=150)

from tkinter.ttk import *
c1=Combobox(window)
c1['values']=("Nepal","Russia","India")
c1.current(0)
c1.place(x=150,y=155)

#check button
l1=tk.Label(window,text="Hobbies",font=("Arial",20))
l1.place(x=5,y=200)

var1=IntVar()# to remove the tick option
c1=Checkbutton(window,text='Playing',var=var1)
c1.place(x=150,y=200)

var2=IntVar()
c1=Checkbutton(window,text='Studying',var=var2)
c1.place(x=250,y=205)

#radio button
l1=tk.Label(window,text="Gender",font=("Arial",20))
l1.place(x=5,y=250)

var=IntVar()# to remove the select option
r1=tk.Radiobutton(window,text='Male',variable=var,value=1)
r1.place(x=150,y=255)

r1=tk.Radiobutton(window,text='Female',variable=var,value=2)
r1.place(x=250,y=255)

r1=tk.Radiobutton(window,text='Other',variable=var,value=3)
r1.place(x=350,y=255)

#scrolled text
l1=tk.Label(window,text="Comment",font=("Arial",20))
l1.place(x=5,y=300)

from tkinter import scrolledtext
txt=scrolledtext.ScrolledText(window,width=30,height=1)
txt.place(x=150,y=305)
txt.insert(tk.INSERT,'write some comment')
#text shown on scrolled box

#spinbox
l1=tk.Label(window,text="Percentage",font=("Arial",20))
l1.place(x=5,y=370)

spin=tk.Spinbox(window,from_=0, to=100,width=5)
spin.place(x=150,y=375)

#BUTTON
from tkinter import messagebox
def btn_clicked():
    #Message box Widget
    messagebox.showinfo('Message Box','You click Submit Button')
b1=tk.Button(window,text="Submit",font=("Arial Bold",20),bg="orange",fg="red",command=btn_clicked)#bg means background and fg means foreground
b1.place(x=150,y=415)


window.geometry("500x500")# Setting up dimension of window
window.mainloop()