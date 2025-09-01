#Juthamas 001 1/3

#GUI
#Graphic User Interface

from tkinter import *

root = Tk()
root.title("ชื่อโปรแกรม") #ชื่อโปรแกรม(title)
root.geometry('500x200') #ขนาดหน้าต่างโปรแกรม
root.configure(bg="#528EA2") #กำหนดสีพื้นหลังของหน้าต่าง
root.iconbitmap('ico/1234.ico')

#ใส่ข้อความในหน้าจอ
L1 = Label(root,text='ชื่อโปรแกรม',bg="yellow",fg="brown").pack()
"""L2 = Label(root,text='ชื่อ........ นามสกุล......',bg="yellow",fg="brown").pack()
L3 = Label(root,text='ชั้น....',bg="yellow",fg="brown").pack()
L4 = Label(root,text='รหัสประจำตัว....',bg="yellow",fg="brown").pack()
L5 = Label(root,text='เขียนอธิบายวันนี้เรียนเรื่องอะไรบ้าง',bg="yellow",fg="brown").pack()"""

#ตำแหน่งของวัตถุ
""".pack(side='left')
.place(x=100,y=50)
.grid(row=1,column=0)""" #เรียงลำดับเริ่มจาก 0

def showMessage(): #ฟังชันก์แสดง...เมื่อกดปุ่ม
    txt2 = txt.get()
    Label(root,text=txt2).pack()

#กล่องข้อความ
txt = StringVar()
Entry(root,textvariable=txt).pack()

#การสร้างปุ่ม button
btn1 = Button(root,text='บันทึก',bg="white",fg="blue",command=showMessage).pack() 


root.mainloop()