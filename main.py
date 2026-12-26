from tkinter import *
import random
from tkinter import messagebox
import pyperclip


# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


    nr_letters = 8
    nr_symbols = 3
    nr_numbers = 3

    password_list = []
    for char in range(0, nr_letters):
        password_list.append(random.choice(letters))

    for char in range(0, nr_symbols):
        password_list.append(random.choice(symbols))

    for char in range(0, nr_numbers):
        password_list.append(random.choice(numbers))

    random.shuffle(password_list)


    password = ""
    for char in password_list:
        password += char

    pass_entry.delete(0, END)
    pass_entry.insert(0, password)
    pyperclip.copy(password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def add_password():
    website = website_entry.get()
    email = email_entry.get()
    password = pass_entry.get()
    if len(website) == 0 or len(email) == 0 or len(password) == 0:
        messagebox.showerror("Error", "Please fill all fields")
    else:
        is_ok = messagebox.askokcancel(title=website, message=f"The detail entered are:- \nEmail : {email}\nWebsite : {website}\nPassword : {password}\n Are you sure you want to continue?")
        if is_ok:
            with open("password.txt", "a") as file:
                file.write(f'{website} | {email} | {password}\n')
                website_entry.delete(0, END)
                pass_entry.delete(0, END)


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx = 50, pady = 50)

canvas = Canvas(width = 200, height = 200)
lock_image = PhotoImage(file = "logo.png")
canvas.create_image(100, 100, image = lock_image)
canvas.grid(row = 0, column = 1)

website_label = Label(text = "Website:", fg = "black")
website_label.grid(row = 1, column = 0, sticky = "EW")


website_entry = Entry(width = 35)
website_entry.grid(row = 1, column = 1, columnspan = 2, sticky = "EW")
website_entry.focus()

email_label = Label(text = "Email/Username:", fg = "black")
email_label.grid(row = 2, column = 0,sticky="EW")

email_entry = Entry(width = 35)
email_entry.grid(row = 2, column = 1, columnspan = 2,sticky="EW")
email_entry.insert(0, "example@email.com")

pass_label = Label(text = "Password:", fg = "black",)
pass_label.grid(row = 3, column = 0,sticky="EW")

pass_entry = Entry(width = 21)
pass_entry.grid(row = 3, column = 1, columnspan = 1, sticky="EW")

generate_button = Button(text="Generate Password",command = generate_password)
generate_button.grid(row = 3, column = 2, sticky = "EW")

add_button = Button(text="Add", width=36, command=add_password)
add_button.grid(row = 4, column = 1, columnspan = 2, sticky = "EW")






window.mainloop()