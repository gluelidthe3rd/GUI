from tkinter import*

lg= Tk()
lg.title("Welcome")
lg.geometry("500x300")
bg = PhotoImage(file = "images\\Image20260620094932.png")
label1 = Label(lg, image = bg)
label1.place(x = 0, y = 0)

userN = Label(lg,text="Username").place(x=40,y=60)

passW = Label(lg,text="Password").place(x=40,y=100)

submB = Button(lg,text="Enter",height=2, width=35,command=lg.destroy).place(x=40,y=130)

UNIA = Entry(lg,width=30).place(x=110,y=60)

UPIA = Entry(lg,show='+',width=30).place(x=110,y=100)

lg.mainloop()