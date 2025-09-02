from currency_converter import CurrencyConverter
import tkinter as tk

from PIL import Image, ImageTk

c = CurrencyConverter()
print(c.convert(10,"USD","INR"))

window = tk.Tk()
window.geometry("500x360")
window.title("Currency Converter")

bg_image = Image.open("currenc.png")  # Replace with your image file
bg_image = bg_image.resize((500, 360), Image.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(window, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

def clicked():
    amount = int(entry1.get())
    cur1 = entry2.get()
    cur2 = entry3.get()
    data = c.convert(amount,cur1,cur2)
    label4 = tk.Label(window,text=data,font = "Times 16 bold").place(x=200,y=300)

label = tk.Label(window,bg="green",fg="yellow",font="Times 30 bold",text= "Currency Converter").place(x=100,y=40)
label1 = tk.Label(window,text = "Enter amount here:",bg="green",fg="white",font="Times 11 bold").place(x=70,y=110)
entry1 = tk.Entry(window)

label2 = tk.Label(window,text = "Enter your currency here:",bg="green",fg="white",font="Times 11 bold").place(x=40,y=150)
entry2 = tk.Entry(window)

label3 = tk.Label(window,text = "Enter your desired currency:",bg="green",fg="white",font="Times 11 bold").place(x=30,y=200)
entry3 = tk.Entry(window)
button = tk.Button(window,text = "click",font = "Times 16 bold",command=clicked).place(x=220,y=250)
entry1.place(x = 270, y=115)
entry2.place(x = 270, y=155)
entry3.place(x = 270, y=205)

window.bg_photo = bg_photo
window.mainloop()