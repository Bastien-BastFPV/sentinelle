import sys
import detection
import platform
import datetime
from tkinter import *
from tkinter.messagebox import showinfo


def send():
    window = Tk()
    window.configure(background="LightGreen")
    window.title("Détecte version de Python")
    window.geometry(f"{window_width}x{window_height}")
    Arthur = Label(window, text=detection, bg="Green", fg="white", height=50, font=("Arial", 50, "bold"))
    Arthur.pack(side=LEFT, pady=20, padx=20)



def rapport():
    import rapport

window_width = 400
window_height = 400
window = Tk()
window.configure(background="LightGreen")
window.title("introTK")
window.geometry(f"{window_width}x{window_height}")
#Taille max de votre écran

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
#calcul du centre de votre écran

def script_lecture():
    # 1. Vérifier les arguments
    if len(sys.argv) < 2:
        print("Usage : python sentinel.py <fichier.log>")
        return


frm_1 = Frame(window, bg="LightGreen")
frm_1.pack(fill=BOTH)

frm_2 = Frame(window, bg="red")
frm_2.pack(fill=BOTH, side=BOTTOM)

python_version1 = Button(frm_1, text="Rapport", command=rapport, bg="green", fg="white", width=10, font=("Arial", 12, "bold"))
python_version1.pack(side=LEFT, pady=20, padx=20)

python_version = Button(frm_1, text="Détecte version de Python", command=send, bg="green", fg="white", width=25, font=("Arial", 12, "bold"))
python_version.pack(side=RIGHT, pady=20, padx=20)

exit = Button(frm_2, text="Exit", command=window.destroy, bg="red", fg="white", width=15, font=("Arial", 25, "bold"))
exit.pack()
window.mainloop()
if __name__ == "__main__":
    main()