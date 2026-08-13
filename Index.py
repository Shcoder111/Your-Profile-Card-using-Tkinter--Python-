from tkinter import *

#Part - 1

Window = Tk()
Window.title('Shcoder_027')
Window.geometry('500x500')

#Part - 2

Title = Label(Window, text= 'Your Profile Card', fg= 'blue', bg= 'goldenrod')
Title.grid(row=0, column=0, columnspan=3, padx=10.10, pady=10.10)

#Part - 3

Name_Label = Label(Window, text='Official Name 👉 ', fg='red', bg='white')
Name_Label.grid(row=1, column=0, padx='10.10', pady='5.5')
#----------------------------------------------------------
Name_Entry = Entry(Window, fg='blue', bg='chocolate', width='25')
Name_Entry.grid(row=1, column=1, padx='10.10', pady='5.5')
#----------------------------------------------------------
Hobby_Label = Label(Window, text='Hobbies 👉 ',fg='black', bg='white')
Hobby_Label.grid(row=2, column=0, padx='10.10', pady='5.5')
#----------------------------------------------------------
Hobby_Entry = Entry(Window, fg= 'blue', bg='lightyellow', width=25)
Hobby_Entry.grid(row=2, column=1, padx='10.10', pady='5.5')

#Part - 4

About_Frame = Frame(Window, relief='raised', borderwidth=3)
About_Frame.grid(row=3, column=0, columnspan=2, padx=10.10, pady=5.5)

About_Label = Label(About_Frame, text='Know me more 👉 ')
About_Label.pack()

About_Text = Text(About_Frame, fg='green', bg='lightyellow', width='40', height='5')
About_Text.pack()

#Part-5

Submit = Button(Window, text='Show My Card', bg='red', fg='white', width=25)
Submit.grid(row=4, column=0, columnspan=2, padx=10, pady=10)




Window.mainloop()