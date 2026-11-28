from tkinter import *

root=Tk()
root.geometry("800x800")
root.title("colour Paint")
root.configure(bg="grey")
pensize=0
pencolour="black"
def setpensize():
    global pensize
    pensize=s1.get()
c1=Canvas(width=800, height=600)
c1.place(x=0,y=200)

b1= Button(root,text="brush",width=10,height=5,font=("Arial",14))
b1.place(x=0,y=0)

b2= Button(root,text="pen",width=10,height=5,font=("Arial",14))
b2.place(x=150,y=0)

b3= Button(root,text="eraser",width=10,height=5,font=("Arial",14))
b3.place(x=300,y=0)

colours=["red","orange","yellow","green","blue","purple","pink"]

l1=Listbox(width=10, height=8)
l1.place(x=450,y=10)

for i in colours:
    l1.insert(END,i)

s1=Scale(from_=0,to=100,orient=HORIZONTAL,length=200)
s1.place(x=550,y=50)


root.mainloop()