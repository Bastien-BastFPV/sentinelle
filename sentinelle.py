import sys
import detection
import platform
import datetime
from tkinter import *
from tkinter.messagebox import showinfo
#=================zone Arthur====================#











#=================zone Bastien====================#
color1 = "#131313"
color2 = "3C3C3C"
color3= "#646464"
color4 = "#B5B5B5"
color5 = "#F3F3F3"

def send():
    window = Tk()
    window.configure(background="LightGreen")
    window.title("Détecte version de Python")
    window.geometry(f"{window_width}x{window_height}")
    Arthur = Label(window, text=detection, bg="Green", fg="white", height=50, font=("Arial", 50, "bold"))
    Arthur.pack(side=LEFT, pady=20, padx=20)



def rapport():
    import rapport

#configurations de la fenetre
window = Tk()
window.title("sentinelle version graphique")
window_width = 400
window_height = 400
window.config()
#taille de l'écran
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
#---------millieu - moitier de la fenetre---------
x_left = int(screen_width/2 - window_width/2)
y_top = int((screen_height/2) - window_height/2)
window.geometry(f"{window_width}x{window_height}"f"+{x_left}+{y_top}")
#crée les frames
frm_center = Frame(window)
frm_center.pack()
lbl_title = Label(frm_center, text="choisisez une option:", font="arial 12 bold")
lbl_title.pack(pady=20)
button_rapport = Button(frm_center, text="rapport.py", font="arial 12 bold")
button_rapport.pack()

window.mainloop()
if __name__ == "__main__":
    main()