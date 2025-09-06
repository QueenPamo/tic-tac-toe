from tkinter import *
from tkinter import messagebox

def ButtonClick(button):
    global x_o, flag
    button['bg']='#2ec4b6'
    if button['text'] == '' and x_o == True:
        button['text'] = 'X'
        x_o = False
        flag = flag+1
    elif button['text'] == '' and x_o ==False:
        button['text'] = 'O'
        x_o = True
        flag = flag+1
    else:
        messagebox.showinfo('Tic Tac Toe', 'Player has already clicked!')


main = Tk()
main.title('Tic tac toe')

x_o = True
flag = 0

button1 = Button(main, text='', font=('arial',60,'bold'),bg='#ffb5a7', fg='white',width=3, command=lambda: ButtonClick(button1)) 
button1.grid(row=0,column=0)
button2 = Button(main, text='', font=('arial',60,'bold'),bg='#ffb5a7', fg='white',width=3, command=lambda: ButtonClick(button2)) 
button2.grid(row=0,column=1)
button3 = Button(main, text='', font=('arial',60,'bold'),bg='#ffb5a7', fg='white',width=3, command=lambda: ButtonClick(button3)) 
button3.grid(row=0,column=2)
button4 = Button(main, text='', font=('arial',60,'bold'),bg='#ffb5a7', fg='white',width=3) 
button4.grid(row=1,column=0)
button5 = Button(main, text='', font=('arial',60,'bold'),bg='#ffb5a7', fg='white',width=3, command=lambda: ButtonClick(button4)) 
button5.grid(row=1,column=1)
button6 = Button(main, text='', font=('arial',60,'bold'),bg='#ffb5a7', fg='white',width=3, command=lambda: ButtonClick(button5)) 
button6.grid(row=1,column=2)
button7 = Button(main, text='', font=('arial',60,'bold'),bg='#ffb5a7', fg='white',width=3, command=lambda: ButtonClick(button6)) 
button7.grid(row=2,column=0)
button8 = Button(main, text='', font=('arial',60,'bold'),bg='#ffb5a7', fg='white',width=3, command=lambda: ButtonClick(button7)) 
button8.grid(row=2,column=1)
button9 = Button(main, text='', font=('arial',60,'bold'),bg='#ffb5a7', fg='white',width=3, command=lambda: ButtonClick(button8)) 
button9.grid(row=2,column=2)
main.mainloop()