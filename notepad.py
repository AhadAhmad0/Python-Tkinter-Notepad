from tkinter import *
from tkinter.messagebox import showinfo
from tkinter.filedialog import askopenfilename , asksaveasfilename
import os

def newfile():
    global file
    root.title("Untitled - Notepad")
    file = None
    TextArea.delete(1.0, END)

def openfile():
    global file
    file = askopenfilename(defaultextension=".txt",filetypes=[("All Files","*.*"),("Text Documents","*.*")])
    if file == "":
        file = None
    else:
        root.title(os.path.basename(file) + "- Notepad")
        TextArea.delete(1.0 , END)
        f = open(file , "r")
        TextArea.insert(1.0 , f.read())
        f.close()

def savefile():
    global file
    if file == None:
        file = asksaveasfilename(initialfile='Untitled.txt', filetypes=[("All Files","*.*"),("Text Documents","*.*")])
        if file == "":
            file = None
        else:
            f = open(file,"w")
            f.write(TextArea.get(1.0, END))
            f.close()
            root.title(os.path.basename(file) + "- Notepad")
            print("File Saved")
    else:
        f = open(file,"w")
        f.write(TextArea.get(1.0, END))
        f.close()

def quitapp():
    root.destroy()

def cut():
    TextArea.event_generate(("<<Cut>>"))

def copy():
    TextArea.event_generate(("<<Copy>>"))

def paste():
    TextArea.event_generate(("<<Paste>>"))
    
def about():
    showinfo("Notepad","Notepad - AHAD")

if __name__ == '__main__':
    root = Tk()
    root.title("Notepad - AHAD")
    root.wm_iconbitmap("")
    root.geometry("644x788")

    # Adding Text Area
    TextArea = Text(root, font="lucida 13")
    file = None
    TextArea.pack(expand=True,fill=BOTH)

    menubar = Menu(root)

    filemenu = Menu(menubar, tearoff=0)

    filemenu.add_command(label="New", command=newfile)

    filemenu.add_command(label="Open", command=openfile)

    filemenu.add_command(label="Save", command=savefile)
    filemenu.add_separator()
    filemenu.add_command(label="Exit" , command=quitapp)
    menubar.add_cascade(label="File", menu=filemenu)

    editmenu = Menu(menubar, tearoff=0)
    editmenu.add_command(label="Cut", command=cut)
    editmenu.add_command(label="Copy", command=copy)
    editmenu.add_command(label="Paste", command=paste)

    menubar.add_cascade(label="Edit", menu=editmenu)

    helpmenu = Menu(menubar, tearoff=0)
    helpmenu.add_command(label="About Notepad", command=about)
    menubar.add_cascade(label="Help", menu=helpmenu)

    root.config(menu=menubar)

    Scroll = Scrollbar(TextArea)
    Scroll.pack(side=RIGHT,fill=Y)
    Scroll.config(command=TextArea.yview)
    TextArea.config(yscrollcommand=Scroll.set)

    root.mainloop()