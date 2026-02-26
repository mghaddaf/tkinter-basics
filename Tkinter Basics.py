import tkinter
screen = tkinter.Tk()
screen.geometry("500x500")
screen.title("System Login")
label1 = tkinter.Label(screen, text = "Username:")
label2 = tkinter.Label(screen, text = "Password:")
label1.pack()
label2.pack()
screen.mainloop()