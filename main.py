import tkinter as tk
from tkinter import *
from tkinter import filedialog
from tkinter.ttk import Combobox
import os
import pyttsx3

root =Tk()
root.title("Text to Speech")
root.geometry("900x450+200+200")
root.resizable(False,False)
root.configure(bg="#F0F8FF")  # Alice blue background

def speaknow():
    engine = pyttsx3.init()
    text = text_area.get(1.0,END).strip()
    gender = gender_combobox.get()
    speed = speed_combobox.get()
    voices = engine.getProperty('voices')

    def setvoice():
        if(gender == 'Male'):
            engine.setProperty('voice',voices[0].id)
            engine.say(text)
            engine.runAndWait()
        else:
            engine.setProperty('voice',voices[1].id)
            engine.say(text)
            engine.runAndWait()
    if(text):
        print(f"Text: '{text}', Gender: {gender}, Speed: {speed}")
        if(speed == 'Fast'):
            engine.setProperty('rate',250)
            setvoice()
        elif(speed == 'Normal'):
            engine.setProperty('rate',150)
            setvoice()
        else:
            engine.setProperty('rate',60)
            setvoice()


def download():
    text = text_area.get(1.0,END).strip()
    gender = gender_combobox.get()
    speed = speed_combobox.get()
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')

    def setvoice():
        if(gender == 'Male'):
            engine.setProperty('voice',voices[0].id)
            engine.save_to_file(text,'speech.mp3')
            engine.runAndWait()
        else:
            engine.setProperty('voice',voices[1].id)
            engine.save_to_file(text,'speech.mp3')
            engine.runAndWait()

    if(text):
        path = filedialog.askdirectory()
        if(path):
            os.chdir(path)
            if(speed == 'Fast'):
                engine.setProperty('rate',250)
                setvoice()
            elif(speed == 'Normal'):
                engine.setProperty('rate',150)
                setvoice()
            else:
                engine.setProperty('rate',60)
                setvoice()


image_icon = PhotoImage(file="speak.png")
root.iconphoto(False,image_icon)


Top_frame = Frame(root,bg="#E6E6FA",width=900,height=100, relief='raised', borderwidth=3)
Top_frame.place(x=0,y=0)

Logo=PhotoImage(file="logo.png")
Label(Top_frame,image=Logo,bg="#E6E6FA").place(x=10,y=5)

Label(Top_frame,text="Text to Speech",font=("Brush Script MT", 24, "italic"),bg="#E6E6FA",fg="#8B0000").place(x=100,y=35)

text_area = Text(root,font=("Brush Script MT", 18),bg="#FFFACD",relief='sunken', borderwidth=2, wrap=WORD)
text_area.place(x=10,y=150,width=500,height=250)

Label(root,text="Voice",font=("Brush Script MT", 16, "bold"),bg="#32CD32",fg="white", relief='raised', borderwidth=2).place(x=580,y=160)
Label(root,text="Speed",font=("Brush Script MT", 16, "bold"),bg="#FFD700",fg="black", relief='raised', borderwidth=2).place(x=760,y=160)

gender_combobox = Combobox(root,values=["Male","Female"],font=("Brush Script MT", 14),state='readonly',width=10)
gender_combobox.place(x=550,y=200)
gender_combobox.set("Male")

speed_combobox = Combobox(root,values=["Fast","Normal","Slow"],font=("Brush Script MT", 14),state='readonly',width=10)
speed_combobox.place(x=730,y=200)
speed_combobox.set("Normal")

imageicon= PhotoImage(file="speak.png")
btn=Button(root,text="Speak",compound=LEFT,image=imageicon,width=130,font=("Brush Script MT", 14, "bold"),bg="#FF6347",fg="white",relief='raised',borderwidth=3,command=speaknow)
btn.place(x=550,y=280)

# Hover animation for Speak button
def on_enter_speak(e):
    btn.config(bg="#FF4500")  # Darker orange

def on_leave_speak(e):
    btn.config(bg="#FF6347")  # Back to original

btn.bind("<Enter>", on_enter_speak)
btn.bind("<Leave>", on_leave_speak)

imageicon2= PhotoImage(file="download.png")
btn2=Button(root,text="Save",compound=LEFT,image=imageicon2,width=130,font=("Brush Script MT", 14, "bold"),bg="#4682B4",fg="white",relief='raised',borderwidth=3,command=download)
btn2.place(x=730,y=280)

# Hover animation for Save button
def on_enter_save(e):
    btn2.config(bg="#4169E1")  # Royal blue

def on_leave_save(e):
    btn2.config(bg="#4682B4")  # Back to original

btn2.bind("<Enter>", on_enter_save)
btn2.bind("<Leave>", on_leave_save)

root.mainloop()
