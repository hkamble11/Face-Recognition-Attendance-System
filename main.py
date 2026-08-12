from tkinter import *
from PIL import ImageTk,Image
from tkinter import filedialog
import matplotlib.pyplot as plt
import os  # accessing the os functions
import check_camera
import Capture_Image
import Train_Image
import Recognize
import csv
import cv2
import tkinter.messagebox

#------------------------Window------------------------------
root = Tk()
root.title("Face Recognition Attendance System")
img = PhotoImage(file='img/p.png')
root.tk.call('wm', 'iconphoto', root._w, img)

#--------------------------Frames----------------------------------
#------------FormFrame
FormFrame = LabelFrame(root,text="Welcome",pady=15,padx=15,fg="black",bg="white",font=('Footlight MT Light',15))
FormFrame.grid(row=0,column=1,padx=1)
#-------------ImageFrame
ImageFrame = LabelFrame(root)
ImageFrame.grid(row=0,column=0)
#-----------------ImageFrame Used
img = Image.open("img/aa.png")
resized=img.resize((450,423), Image.Resampling.LANCZOS)
nimg=ImageTk.PhotoImage(resized)

imgl=Button(ImageFrame,image=nimg,compound = LEFT)
imgl.grid(row=0,column=0)

#------------------Functions-------------------------
#-----calling the camera test function from check camera.py file-----
def checkCamera():
    check_camera.camer()
   
# -----calling the take image function form capture CaptureFaces file----
# counting the numbers
def CaptureFaces():
    def is_number(s):
        try:
            float(s)
            return True
        except ValueError:
            pass

        try:
            import unicodedata
            unicodedata.numeric(s)
            return True
        except (TypeError, ValueError):
            pass

        return False 

 # Take image function        
    def takeImages():
        # Id = input("Enter Your Id: ")
        # name = input("Enter Your Name: ")
        Id = e1.get()
        name = e2.get()
        if(is_number(Id) and name.isalpha()):
            cam = cv2.VideoCapture(0)
            harcascadePath = "haarcascade_frontalface_default.xml"
            detector = cv2.CascadeClassifier(harcascadePath)
            sampleNum = 0

            while(True):
                ret, img = cam.read()
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                faces = detector.detectMultiScale(gray, 1.3, 5, minSize=(30,30),flags = cv2.CASCADE_SCALE_IMAGE)
                for(x,y,w,h) in faces:
                    cv2.rectangle(img, (x, y), (x+w, y+h), (10, 159, 255), 2)
                    #incrementing sample number
                    sampleNum = sampleNum+1
                    #saving the captured face in the dataset folder TrainingImage
                    cv2.imwrite("TrainingImage" + os.sep +name + "."+Id + '.' +
                                str(sampleNum) + ".jpg", gray[y:y+h, x:x+w])
                    #display the frame
                    cv2.imshow('frame', img)
                #wait for 100 miliseconds
                if cv2.waitKey(100) & 0xFF == ord('q'):
                    break
                # break if the sample number is more than 100
                elif sampleNum > 100:
                    break
            cam.release()
            cv2.destroyAllWindows()
            res = "Images Saved for ID : " + Id + " Name : " + name
            row = [Id, name]
            with open("StudentDetails"+os.sep+"StudentDetails.csv", 'a+') as csvFile:
                writer = csv.writer(csvFile)
                writer.writerow(row)
            csvFile.close()
        else:
            if(is_number(Id)):
                tkinter.messagebox.showinfo("Check Camera.",  "Enter Alphabetical Name")
                # print("Enter Alphabetical Name")
            if(name.isalpha()):
                tkinter.messagebox.showinfo("Check Camera.",  "Enter Numeric ID")
                # print("Enter Numeric ID")

    # -----Entering the Student Deaties----
    master = Tk()
    master.title("Face Recognition Attendance System")
    imga = PhotoImage(file='img/p.png')
    #Label
    myText=StringVar()
    Label(master, text="Enter Your Id:",pady=15,padx=15,fg="#28B",font=('Tw Cen MT Condensed',17)).grid(row=0, sticky=W)
    Label(master, text="Enter Your Name",pady=15,padx=15,fg="#28B",font=('Tw Cen MT Condensed',17)).grid(row=1, sticky=W)

    #Input Field 
    e1 = Entry(master,fg="black",bg="white",font=('Century Gothic',13,'bold'))
    e2 = Entry(master,fg="black",bg="white",font=('Century Gothic',13,'bold'))
    #Grids
    e1.grid(row=0, column=1,pady=15,padx=15)
    e2.grid(row=1, column=1,pady=15,padx=15)
    #Button 
    b = Button(master, text="Capture Face", command=takeImages,bg="white",highlightbackground = "black",fg="#28B",font=('Footlight MT Light',13,'bold'))
    b.grid(row=3, column=0,columnspan=3, rowspan=3,sticky=W+E+N+S, padx=10, pady=10)
    
    mainloop()

#-----calling the train images from train_images.py file---
def Trainimages():
    Train_Image.TrainImages()

#----calling the recognize_attendance from recognize.py file----
def RecognizeFaces():
    Recognize.recognize_attendence()

#----calling the Auto Mail from automail.py file----
def auto_mail():
    os.system("py automail.py")

#----calling the Close Window file----    
def close_window():
    MsgBox = tkinter.messagebox.askquestion ('Exit Application','Are you sure you want to exit the application',icon = 'warning')
    if MsgBox == 'yes':
       root.destroy()
    else:
        tkinter.messagebox.showinfo('Return','You will now return to the application screen')
    
#-----------------FormFrame Used-------------
#--------------------------------Button Images -----------------------------------
i = Image.open("img/cc.png")
resized=i.resize((200,30), Image.Resampling.LANCZOS)
cc=ImageTk.PhotoImage(resized)

i = Image.open("img/cf.png")
resized=i.resize((200,30), Image.Resampling.LANCZOS)
cf=ImageTk.PhotoImage(resized)

i = Image.open("img/ti.png")
resized=i.resize((200,30), Image.Resampling.LANCZOS)
ti=ImageTk.PhotoImage(resized)

i = Image.open("img/ra.png")
resized=i.resize((300,30), Image.Resampling.LANCZOS)
ra=ImageTk.PhotoImage(resized)

i = Image.open("img/am.png")
resized=i.resize((160,30), Image.Resampling.LANCZOS)
am=ImageTk.PhotoImage(resized)

i = Image.open("img/q.png")
resized=i.resize((100,30), Image.Resampling.LANCZOS)
q=ImageTk.PhotoImage(resized)

#--------------------------- Label,Buttons, Entry, Checkbox, RadioButtion-----------------------

t=Label(FormFrame,text="Face Recognition Attendance System",fg="black",bg="white",font=('Lucida Sans Unicode',12,'bold'))
a=Button(FormFrame, image=cc, command=checkCamera,)
b=Button(FormFrame, image=cf, command=CaptureFaces)
c=Button(FormFrame,image=ti, command=Trainimages)
d=Button(FormFrame,image=ra, command=RecognizeFaces)
e=Button(FormFrame,image=am, command=auto_mail)
f=Button(FormFrame,image=q, command=close_window)

#------------------------------------Grid------------------------------------
t.grid(row=0,column=3,pady=2)
a.grid(row=1,column=3,pady=13)
b.grid(row=2,column=3,pady=13)
c.grid(row=3,column=3,pady=13)
d.grid(row=4,column=3,pady=14)
e.grid(row=5,column=3,pady=14)
f.grid(row=6,column=3)

#--------------------Processing Data Acquired----------------------------

root.mainloop()


