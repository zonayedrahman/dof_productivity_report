import tkinter as tk



def gui_main():

    gui = tk.Tk()
    gui.title("Chart Dispenser")
    
    exit_button = tk.Button(gui, text='Exit', width=25, command=gui.destroy)
    exit_button.pack()
    gui.mainloop()



