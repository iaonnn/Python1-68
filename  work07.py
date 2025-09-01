#Juthamas 001 1/3

from tkinter import *

main = Tk()
main.title("โปรแกรมบันทึกข้อมูลส่วนตัว") #ชื่อโปรแกรม(title)
main.geometry('500x300')

#ชื่อ
L1 = Label(main,text='ชื่อ :').grid(row=0,column=0)
#textbox ชื่อ
txt1 = StringVar()
Entry(main,textvariable=txt1).grid(row=0,column=1)
#นามสกุล
L2 = Label(main,text='นามสกุล :').grid(row=0,column=2)
#textbox นามสกุล
txt2 = StringVar()
Entry(main,textvariable=txt2).grid(row=0,column=3)

#ระดับชั้น
L3 = Label(main,text='ระดับชั้น :').grid(row=1,column=0)
#textbox ะดับชั้น
txt3 = StringVar()
Entry(main,textvariable=txt3).grid(row=1,column=1)
#รหัส
L4 = Label(main,text='รหัส :').grid(row=1,column=2)
#textbox รหัส
txt4 = StringVar()
Entry(main,textvariable=txt4).grid(row=1,column=3)

def showMessage(): #ฟังชันก์แสดง...เมื่อกดปุ่ม
    T1 = txt1.get()
    T2 = txt2.get()
    T3 = txt3.get()
    T4 = txt4.get()
    Label(main,text='คุณชื่อ'+T1+' '+T2).grid()
    Label(main,text='ระดับชั้น'+T3+' '+'รหัส'+T4).grid()

#ปุ่มกด
btn1 = Button(main,text='บันทึก',command=showMessage).grid(row=4)

main.mainloop()
