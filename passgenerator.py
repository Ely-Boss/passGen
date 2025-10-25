from string import *
from random import *
from tkinter import *

# Fonction générant le mot de passe
def passGenerator():
    minvalues=6
    maxvalues=10
    # propriétés de string
    charts=ascii_letters+digits
    password="".join(choice(charts)for x in range(randint(minvalues,maxvalues)))
    entryEmpty()
    entry1.insert(0,password)

# Pour vider le champ
def entryEmpty():
    entry1.delete(0,END)

    
window=Tk()
window.title("PassGen - Générateur de mots de passe")
window.geometry("1000x600")
window.minsize(800,400)
window.config(background="#a9d1e0")
window.iconbitmap("favicon.ico")
# insertion de l'image
widht=200
height=200

frame0=Frame(window,bg="#a9d1e0")
frame0.pack(expand=YES)
frame1=Frame(frame0,bg="#a9d1e0")
img1Bitmap=PhotoImage(file="cadenas.png")
img1Bitmap.zoom(25).subsample(30)
frame1.grid(row=0,column=0,sticky=W)
frame1.grid(row=0,column=0,sticky=W)
canvas1=Canvas(frame1, width=widht,height=height,bg='#a9d1e0', bd=0, highlightthickness=0)
canvas1.create_image(widht/2, height/2,image=img1Bitmap)
canvas1.pack(expand=YES)

frame2=Frame(frame0,bg="#a9d1e0")
frame2.grid(row=0,column=1,sticky=W)
label1=Label(frame2, text="PassGen",font=("courrier",20), fg="black", bg="#a9d1e0")
label2=Label(frame2, text="Générateur de mots de passe",font=("courrier", 13), fg="black", bg="#a9d1e0")
label1.pack()
label2.pack()
entry1=Entry(frame2,font=("courrier", 13), fg="black", bg="#a9d1e0",bd=1,highlightthickness=1)
btn1=Button(frame2,text="Générer un mot de passe",activebackground="white",background="black",fg="white",activeforeground="black", command=passGenerator)
entry1.pack(expand=YES,fill=X,pady=10)
btn1.pack(pady=15,fill=X)

# Menu
mainMenu=Menu(window)
file_Menu=Menu(mainMenu,tearoff=0)
file_Menu.add_command(label="Nouveau mot de passe",command=passGenerator)
file_Menu.add_command(label="Vider",command=entryEmpty)
file_Menu.add_command(label="Quitter/Fermer",command=window.quit)
mainMenu.add_cascade(label="Options",menu=file_Menu)
# Configuration
window.config(menu=mainMenu)


frame3=Frame(window,bg="#a9d1e0")
label3=Label(frame3, text="Copyright, JJC 2025",font=("courrier", 13), fg="black", bg="#a9d1e0")
label3.pack()
frame3.pack(expand=YES,side=BOTTOM)
window.mainloop()