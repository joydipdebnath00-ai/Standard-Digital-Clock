# import some libraries and modules
import time
import tkinter as tk

root= tk.Tk()
root.title("Standard Digital Clock")

def current_time():
     # finf current time and display on the clock
     # update the time every 1000 milliseconds
    string= time.strftime('%H:%M:%S %p \n %d-%m-%Y')
    label.config(text=string)
    label.after(1000, current_time)


# main Structure of the clock
label= tk.Label(
    root,
    font=("ds-digital", 80, 'bold'),
    background= 'Yellow',
    foreground= 'Black'
)   

label.pack(anchor='center')  # for displaying the clock in the center of the window

current_time()  # call the function to display the time
root.mainloop()  # run the main loop of the tkinter application


