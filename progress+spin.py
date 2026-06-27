from tkinter import *
from tkinter.ttk import *
import time
loading = Tk()
loading.geometry("200x75")
progress= Progressbar(loading,orient=HORIZONTAL,length=150)
def start():
    progress["value"]=5
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=10
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=20
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=25
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=30
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=35
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=40
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=45
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=50
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=55
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=60
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=65
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=70
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=75
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=80
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=85
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=90
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=95
    loading.update_idletasks()
    time.sleep(1)
    progress["value"]=100
    loading.update_idletasks()
    progress.destroy()
    start1.destroy()
    spinbox = Spinbox(loading,from_=0,to=50)
    spinbox.place(x=40,y=20)

progress.place(x=20,y=20)
start1 = Button(loading,text="Start?",command=start)
start1.place(x=50,y=40)


   






mainloop()