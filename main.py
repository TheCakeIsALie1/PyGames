from tkinter import *

root = Tk()
root.title("PyGames")
root.geometry("1000x800")

def login(username, password):
    try:
        with open(f"User_info/{username}") as user:
            user_password = user.readline()
            if user_password == password:
                main()
    
    except:
        print("Username not found")

def create_account(username, password):
    with open(f"User_info/{username}", "w") as user:
        user.write(password)
    
    user_login()

def user_login():
    frame = Frame(root, width=1000, height=800, bg='black')
    frame.place(x=0, y=0)

    username_label = Label(frame, text='Username', bg='black', fg='white', font=('Arial', 30))
    username_label.place(x=300, y=200)

    username_entry = Entry(frame, width=50)
    username_entry.place(x=305, y=250)

    password_label = Label(frame, text='Password', bg='black', fg='white', font=("Arial", 30))
    password_label.place(x=300, y=320)

    password_entry = Entry(frame, width=50)
    password_entry.place(x=305, y=370)

    login_button = Button(frame, text='Login', font=("Arial", 15), command=lambda: login(username_entry.get(), password_entry.get()))
    login_button.place(x=305, y=440)

    signup_button = Button(frame, text='Sign Up', font=("Arial", 15), command=sign_up)
    signup_button.place(x=305, y=490)

def sign_up():
    frame = Frame(root, width=1000, height=800, bg='black')
    frame.place(x=0, y=0)

    username_label = Label(frame, text='Username', bg='black', fg='white', font=('Arial', 30))
    username_label.place(x=300, y=200)

    username_entry = Entry(frame, width=50)
    username_entry.place(x=305, y=250)

    password_label = Label(frame, text='Password', bg='black', fg='white', font=("Arial", 30))
    password_label.place(x=300, y=320)

    password_entry = Entry(frame, width=50)
    password_entry.place(x=305, y=370)

    createaccount_button = Button(frame, text='Login', font=("Arial", 15), command=lambda: create_account(username_entry.get(), password_entry.get()))
    createaccount_button.place(x=305, y=440)

def main():
    frame = Frame(root, width=1000, height=800, bg='black')
    frame.place(x=0, y=0)

    main_label = Label(frame, text='PyGames', bg='black', fg='white', font=('Arial', 50))
    main_label.place(x=350, y=50)

user_login()

root.mainloop()