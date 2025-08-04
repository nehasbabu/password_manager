from tkinter import *
from tkinter import messagebox
from random import randint,shuffle,choice
import pyperclip
import json
def genbutton():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
    password_letter=[choice(letters) for char in range(randint(8, 10))]
    password_symbol=[choice(symbols) for char in range(randint(2, 4))]
    password_numbers=[choice(numbers) for char in range(randint(2, 4))]
    password_list=password_letter+password_numbers+password_symbol
    shuffle(password_list)
    password ="".join(password_list)
    pass_entry.insert(0,password)
    pyperclip.copy(password)
def searchbutton():
    webget = web_entry.get().title()
    try:
        with open("password.json", "r") as f:
            json_data = json.load(f)
    except FileNotFoundError:
        messagebox.showerror(title="Error",message="No data file found")
    else:
        if webget in json_data:
            messagebox.showinfo(title=f"{webget}",message=f"Email id={json_data[webget]["email"]}\nPassword={json_data[webget]["password"]}")
        else:
            messagebox.showerror(title="Key error",message=f"{webget} has not associated password saved")
def addbutton():
    webget=web_entry.get()
    emailget=email_entry.get()
    passget=pass_entry.get()
    my_data={webget:{
        "email":emailget,
        "password":passget
    }
             }
    if len(webget)==0 or len(passget)==0:
        messagebox.showinfo(title="Oops",message="Please dont leave any field empty!")
    else:
        try:
            with open("password.json","r") as f:
                #
                json_data=json.load(f)
        except FileNotFoundError:
            with open("password.json", "w") as f:
                json.dump(my_data, f, indent=4)
        else:
            json_data.update(my_data)
            with open("password.json", "w") as f:
                json.dump(json_data, f, indent=4)
        finally:
            web_entry.delete(0, END)
            pass_entry.delete(0,END)
window=Tk()
window.title("Password Manager")
window.config(padx=50,pady=50)
canva=Canvas(width=200,height=200)
logo=PhotoImage(file="logo.png")
canva.create_image(100,100,image=logo)
canva.grid(row=0,column=1)
website=Label(text="Website: ")
website.grid(row=1,column=0)
email=Label(text="Email/Username:")
email.grid(row=2,column=0)
password=Label(text="Password:   ")
password.grid(column=0,row=3)
web_entry=Entry(width=21)
web_entry.grid(row=1,column=1)
web_entry.focus()
email_entry=Entry(width=35)
email_entry.grid(row=2,column=1,columnspan=2)
email_entry.insert(0,"nehasb2004@gmail.com")
pass_entry=Entry(width=21)
pass_entry.grid(row=3,column=1)
generate=Button(text="Generate Password",command=genbutton)
generate.grid(row=3,column=2)
add=Button(text="Add",width=36,command=addbutton)
add.grid(row=4,column=1,columnspan=2)
search_button=Button(text="Search",command=searchbutton,width=13)
search_button.grid(row=1,column=2)
window.mainloop()