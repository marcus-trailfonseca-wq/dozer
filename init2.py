import tkinter as tk
from PIL import Image, ImageTk
import random
root = tk.Tk()

dozerimg1 = Image.open("dozer.jpg.jfif")
dozerimg2 = ImageTk.PhotoImage(dozerimg1)

do1 = Image.open("dozer.jpg.jfif")
do2 = do1.resize((200,200))
do3 = ImageTk.PhotoImage(do2)

dozback1=Image.open("download (5).jfif")
dozback2= dozback1.resize((700, 700))
dozback3=ImageTk.PhotoImage(dozback2)
label1 = tk.Label(root, image = dozback3)
label1.pack()
root.configure(bg="black")
root.geometry("700x700")


label = tk.Label(root, text = "5 nights at dozers", fg="yellow", bg="black", font=("Courier", 20))
label.place(x=350, y=200, anchor="center",)

def withdraw():
    root.withdraw()
    for x in range(0, 500):
        dozer = tk.Toplevel()
        dozer.geometry("300x300")
        dozer.configure(bg="black", relief="sunken")
        drng = random.randint(1,10)
        if drng == 1:
            dozerlable = tk.Label(dozer, image=do3, bg="black")
            dozerlable.place(x=150, y=150, anchor="center")
        else:
            dozerlable = tk.Label(dozer, text="", bg="black")
            dozerlable.place(x=150, y=150, anchor="center")
withdrawbutton = tk.Button(root,command=withdraw,bg="black", font=("Courier",20), foreground="blue", image=dozerimg2,)
withdrawbutton.place(x=350,y=350, anchor="center")

root.mainloop()