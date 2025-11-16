from tkinter import*
from datetime import date
sample=Tk()
sample.title("This is my demo window")
sample.geometry("400x300")
l1=Label(text="hello Everyone!",bg="blue",fg="white",width=300,height=1)
l2=Label(text="Enter your name",bg="lightblue",fg="white",width=300,height=1)
t1=Entry()
t2=Text(height=2)
def displaymessage():
    name=t1.get()
    message="Nice to meet you "+name
    m2="\nToday's date is "
    t2.insert(END,message)
    t2.insert(END,m2)
    t2.insert(END,str(date.today()))
b1=Button(text="Submit",bg="red",fg="black",width=100,command=displaymessage)
l1.pack()
l2.pack()
t1.pack()
b1.pack()
t2.pack()
sample.mainloop()