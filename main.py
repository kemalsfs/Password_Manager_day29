from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip


def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]

    password_list = password_letters + password_symbols + password_numbers
    shuffle(password_list)

    random_password = "".join(password_list)
    password.insert(0, random_password)
    pyperclip.copy(random_password)


def save():
    website_name = website.get()
    username_name = username.get()
    password_name = password.get()

    if len(website_name) == 0:
        messagebox.showinfo(title="Warning!", message="You left the website empty")
    elif len(username_name) == 0:
        messagebox.showinfo(title="Warning!", message="You left the username empty")
    elif len(password_name) == 0:
        messagebox.showinfo(title="Warning!", message="You left the password empty")
    else:
        is_ok = messagebox.askokcancel(title=website_name, message=f"These are the details entered:"
                                                                   f" \nEmail: {username_name} "
                                                                   f"\nPassword: {password_name} \nIs it ok to save?")
        if is_ok:
            with open(file="password_data.txt", mode="a") as f:
                f.write(f"{website_name} | {username_name} | {password_name}\n")
            website.delete(0, END)
            username.delete(0, END)
            password.delete(0, END)
            username.insert(0, "kemalsfs5234@gmail.com")
            website.focus()


window = Tk()
window.title("Password Manager")
window.config(padx=20, pady=20)

canvas = Canvas(width=200, height=189)
the_logo = PhotoImage(file="logo.png")
canvas.create_image(100, 95, image=the_logo)
canvas.grid(row=0, column=1)

text_1 = Label(text="Website:")
text_1.grid(row=1, column=0)

text_2 = Label(text="Email/Username:")
text_2.grid(row=2, column=0)

text_3 = Label(text="Password")
text_3.grid(row=3, column=0)

website = Entry(width=35)
website.grid(row=1, column=1, columnspan=2)
website.focus()

username = Entry(width=35)
username.grid(row=2, column=1, columnspan=2)
username.insert(0, "kemalsfs5234@gmail.com")

password = Entry(width=25)
password.grid(row=3, column=1)

generate = Button(text="Generate", command=generate_password)
generate.grid(row=3, column=2)

add = Button(text="Add", width=35, command=save)
add.grid(row=4, column=1, columnspan=2)

window.mainloop()
