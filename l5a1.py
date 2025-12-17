from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

r = Tk()
r.title("Cash Counting machine")
r.configure(bg="black")
r.geometry("700x450")

ulod = Image.open("cash.jpg")

ulod=ulod.resize((300, 300))
image = ImageTk.PhotoImage(ulod)
lab = Label(r, image=image, bg="light blue")
lab.place(x=180, y=20)

lab1 = Label(r, text="Hey user! Welcome to Demolinater counter Application", bg="grey")
lab.place(relx=0.5, y=340, anchor=CENTER)

def msg():
    msgbox = messagebox.showinfo("Alert!", "Do you want to do demolition count")
    if msgbox == 'ok':
        topwin()
        
btt1 = Button(r, text="Let get started", command=msg, bg="brown", fg="white")
btt1.place(x=260, y=360)

def topwin():
    top = Toplevel()
    top.title("Denomination calculator")
    top.configure(bg="Blue")

    top.geometry("700x450+100+100")
    lab = Label(top, text="Enter total amount", bg="light grey")
    ety = Entry(top)
    lbl = Label(top, text="Here are no. of notes in each demonition")

    l1 = Label(top, text="2000", bg="light grey")
    l2 = Label(top, text="500", bg="light grey")
    l3 = Label(top, text="100", bg="light grey")

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)

    def calculate():
        try:
            global amount
            amount = int(ety.get())
            n2000 = amount // 2000
            amount %= 2000
            n500 = amount // 500
            amount %= 500
            n100 = amount // 100
            amount %= 100

            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)

            t1.insert(END, str(n2000))
            t2.insert(END, str(n500))
            t3.insert(END, str(n100))
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")

    btn = Button(top, text="Calculater",command=calculate ,bg="Light grey", fg="black")

    lab.place(x=230, y=50)
    ety.place(x=200, y=80)
    btn.place(x=240, y=120)
    lbl.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)

    top.mainloop()

r.mainloop()