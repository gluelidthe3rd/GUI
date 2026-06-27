from tkinter import*

lg= Tk()
lg.title("Newsletter")
lg.geometry("600x200")
lg.config(background="light blue")
explain = Label(lg,text="Want our newsletter? Enter your email!").place(x=150,y=20)
email = Label(lg,text="Email:").place(x=40,y=60)
emailb = Button(lg,text="Enter",height=2, width=35,command=lg.destroy).place(x=150,y=130)

ENTER = Entry(lg,width=70).place(x=110,y=60)


lg.mainloop()