from tkinter import Tk,Label,Frame,Entry,Button,messagebox,filedialog
import random
from tkinter.ttk import Combobox
import time
import project_tables
import sqlite3
import gmail
from gmail import Message
from tkintertable import TableCanvas,TableModel
from PIL import Image,ImageTk
import os
import shutil

file=open('gmail_login.txt')
email,apppass=file.read().split(',')
file.close()

win=Tk()
win.state('zoomed')
win.resizable(width=False,height=False)
win.configure(bg='light blue')

title=Label(win,text="Banking Automation",font=('bodoni mt',40,'bold','underline'),bg='light blue',fg='blue')
title.pack()

date=time.strftime("%d-%B-%Y")
currdate=Label(win,text=date,font=('arial',15),bg='light blue')
currdate.pack()

img=Image.open("bank logo.jpg").resize((200,99))
bitmap_img=ImageTk.PhotoImage(img,master=win)

lbl_img=Label(win,image=bitmap_img)
lbl_img.place(relx=0,rely=0,relheight=.120,relwidth=.12)

footer=Label(win,text="By:Nitin Sharma @Id-2024/31525\nducatnoida sec-16",font=('bodoni mt',20,'bold','underline'),bg='light blue')
footer.pack(side='bottom')

def main_screen():
    frm=Frame(win,highlightbackground='black',highlightthickness=1)
    frm.configure(bg='white')
    frm.place(relx=0,rely=.12,relwidth=1,relheight=.8)

    #Captcha_code
    code_cap='' 
    for i in range(3):
        i=random.randint(65,90)
        c=chr(i)
        j=random.randint(0,9)
        code_cap=code_cap+str(j)+c

    def forgot_pass():
        frm.destroy()
        forgotpass_screen()

    def login():
        acn_type=cb_type.get()
        acno=e_acn.get()
        pswd=e_pass.get()
        user_cap=e_captcha.get()
        
        if acno=="" or pswd=="" or user_cap=="":
            messagebox.showerror("login","Empty fields are not allowed")
            return
        if acn_type=='Admin' and acno=='0' and pswd=='admin':
            if user_cap==code_cap:
                frm.destroy()
                welcome_admin_screen()
            else:
                messagebox.showerror('login','invalid captcha')       
        elif acn_type=='User':
            if user_cap==code_cap:
                #code to fetch data from database
                conobj=sqlite3.connect('bank.sqlite')
                curobj=conobj.cursor()
                curobj.execute('select * from users where users_acno=? and users_pass=?',(acno,pswd))
                tup=curobj.fetchone()
                if tup==None:
                    messagebox.showerror("Login","Invalid ACN/Pass")
                    return
                else:
                    global welcome_user,user_acno
                    user_acno=tup[0]
                    welcome_user=tup[1]
                    frm.destroy()
                    welcome_user_screen()
        else:
            messagebox.showerror('login','invalid acn or password')

    lbl_type=Label(frm,text="A/C Type:",font=('arial',15,'bold'),bg='white')
    lbl_type.place(relx=.36,rely=.1)
    
    cb_type=Combobox(frm,values=['----select a/c type----','User','Admin'],font=('arial',15))
    cb_type.current(0)
    cb_type.place(relx=.43,rely=.1)

    lbl_acn=Label(frm,text="A/C No:",font=('arial',15,'bold'),bg='white')
    lbl_acn.place(relx=.36,rely=.2)
    
    e_acn=Entry(frm,font=('arial',15,'bold'),bd=4)
    e_acn.place(relx=.43,rely=.2)
    e_acn.focus()

    lbl_pass=Label(frm,text="Password:",font=('arial',15,'bold'),bg='white')
    lbl_pass.place(relx=.36,rely=.3)
    
    e_pass=Entry(frm,font=('arial',15,'bold'),bd=4,show='*')
    e_pass.place(relx=.43,rely=.3)

    def refresh():
        frm.destroy()
        main_screen()

    def login_reset():
        cb_type.delete(0,"end")
        e_acn.delete(0,"end")
        e_pass.delete(0,"end")
        e_captcha.delete(0,"end")

    lbl_captcha=Label(frm,text=f"{code_cap}",font=('arial',15,'bold'),bg='white',fg='green')
    lbl_captcha.place(relx=.44,rely=.4)

    btn_refresh=Button(frm,text='Refresh',command=refresh,font=('arial',15,'bold'),bd=4)
    btn_refresh.place(relx=.51,rely=.39,relheight=.05,relwidth=.06)

    lbl_captcha2=Label(frm,text="Enter Captcha:",font=('arial',15,'bold'),bg='white')
    lbl_captcha2.place(relx=.33,rely=.47)

    e_captcha=Entry(frm,font=('arial',15,'bold'),bd=4,show='*')
    e_captcha.place(relx=.43,rely=.47)

    btn_login=Button(frm,text='Login',font=('arial',15,'bold'),bd=4,command=login)
    btn_login.place(relx=.44,rely=.56)

    btn_reset=Button(frm,text='Reset',command=login_reset,font=('arial',15,'bold'),bd=4)
    btn_reset.place(relx=.51,rely=.56)

    btn_forgotpass=Button(frm,text='Forgot Password',font=('arial',15,'bold'),bd=4,command=forgot_pass)
    btn_forgotpass.place(relx=.43,rely=.65,relwidth=.15)

def forgotpass_screen():
    frm=Frame(win,highlightbackground='black',highlightthickness=1)
    frm.configure(bg='white')
    frm.place(relx=0,rely=.12,relwidth=1,relheight=.8)

    frm_title=Label(frm,text="Password Recovery Screen",font=('arial',18,'bold'),bg='white',fg='green')
    frm_title.pack()

    def back():
        frm.destroy()
        main_screen()

    def forgot_reset():
        e_acn.delete(0,"end")
        e_mob.delete(0,"end")
        e_email.delete(0,"end")

    def forgotpass_db():
        uacno=e_acn.get()
        umob=e_mob.get()
        uemail=e_email.get()
        if uacno=="" or umob=="" or uemail=="":
            messagebox.showerror("Submit","Empty fields are not allowed")
            return
        #code to fetch data from database
        conobj=sqlite3.connect('bank.sqlite')
        curobj=conobj.cursor()
        curobj.execute('select users_name,users_pass from users where users_acno=? and users_email=? and users_mob=?',(uacno,uemail,umob))
        tup=curobj.fetchone()
        if tup==None:
            messagebox.showerror("Forgot Pass","Invalid Details")
            return
        else:
            global uname,upass
            uname=tup[0]
            upass=tup[1]
            #code to generate otp
            otp=random.randint(1000,9999)

            try:
                #code to sent email otp
                con=gmail.GMail(email,apppass)
                utext=f'''Hello,{uname},
                OTP to recover password is {otp}

                Thanks
                ABC Bank Corp        
                '''
                msg=gmail.Message(to=uemail,subject='OTP for password recovery',text=utext)
                con.send(msg)
                messagebox.showinfo('New User','Mail sent successfully')

                lbl_otp=Label(frm,text="OTP",font=('arial',15,'bold'),bg='powder blue')
                lbl_otp.place(relx=.34,rely=.55)

                e_otp=Entry(frm,font=('arial',15,'bold'),bd=4)
                e_otp.place(relx=.4,rely=.55)

                def verify_otp():
                    if otp==int(e_otp.get()):
                        messagebox.showinfo('Forgot Pass',f'Your Pass is:{upass}')
                    else:
                        messagebox.showerror('Forgot Pass','Invalid OTP')
            
                btn_otp=Button(frm,text='verify',font=('arial',15,'bold'),bd=4,command=verify_otp)
                btn_otp.place(relx=.54,rely=.55)
            
            except:
                messagebox.showerror('Network Problem','Something went wrong with network')



    btn_back=Button(frm,text='Back',font=('arial',15,'bold'),bd=4,command=back)
    btn_back.place(relx=0,rely=.0)

    lbl_acn=Label(frm,text="A/C No:",font=('arial',15,'bold'),bg='white')
    lbl_acn.place(relx=.33,rely=.15)

    e_acn=Entry(frm,font=('arial',15,'bold'),bd=4)
    e_acn.place(relx=.4,rely=.15)
    e_acn.focus()

    lbl_mob=Label(frm,text="Mob No:",font=('arial',15,'bold'),bg='white')
    lbl_mob.place(relx=.33,rely=.25)

    e_mob=Entry(frm,font=('arial',15,'bold'),bd=4)
    e_mob.place(relx=.4,rely=.25)

    lbl_email=Label(frm,text="Email ID:",font=('arial',15,'bold'),bg='white')
    lbl_email.place(relx=.33,rely=.35)

    e_email=Entry(frm,font=('arial',15,'bold'),bd=4)
    e_email.place(relx=.4,rely=.35)

    btn_submit=Button(frm,text='Submit',command=forgotpass_db,font=('arial',15,'bold'),bd=4)
    btn_submit.place(relx=.4,rely=.45)

    btn_reset=Button(frm,text='Reset',command=forgot_reset,font=('arial',15,'bold'),bd=4)
    btn_reset.place(relx=.48,rely=.45)


def welcome_admin_screen():
    frm=Frame(win,highlightbackground='black',highlightthickness=1)
    frm.configure(bg='white')
    frm.place(relx=0,rely=.12,relwidth=1,relheight=.8)

    frm_title=Label(frm,text="Admin Home Screen",font=('arial',18,'bold'),bg='white',fg='green')
    frm_title.pack()

    def logout():
        frm.destroy()
        main_screen()

    def newuser():
        frm.destroy()
        newuser_screen()

    def deleteuser():
        frm.destroy()
        deleteuser_screen()

    def viewuser():
        frm.destroy()
        viewuser_screen()
        
    btn_logout=Button(frm,text='Logout',font=('arial',15,'bold'),bd=4,command=logout)
    btn_logout.place(relx=.94,rely=.0)

    btn_openuser=Button(frm,text='Open User Account',font=('arial',15,'bold'),bd=4,fg='black',bg='sky blue',command=newuser)
    btn_openuser.place(relx=.0,rely=.1,relwidth=.15)

    btn_deleteuser=Button(frm,text='Delete User Account',command=deleteuser,font=('arial',15,'bold'),bd=4,fg='black',bg='sky blue')
    btn_deleteuser.place(relx=.0,rely=.25,relwidth=.15)

    btn_viewuser=Button(frm,text='View User Account',command=viewuser,font=('arial',15,'bold'),bd=4,fg='black',bg='sky blue')
    btn_viewuser.place(relx=.0,rely=.4,relwidth=.15)


def newuser_screen():
    frm=Frame(win,highlightbackground='black',highlightthickness=1)
    frm.configure(bg='white')
    frm.place(relx=0,rely=.12,relwidth=1,relheight=.8)

    frm_title=Label(frm,text="Open New Account",font=('arial',18,'bold'),bg='white',fg='green')
    frm_title.pack()

    def logout():
        frm.destroy()
        main_screen()

    def back():
        frm.destroy()
        welcome_admin_screen()

    def newuser_reset():
        e_name.delete(0,"end")
        e_mob.delete(0,"end")
        e_email.delete(0,"end")
        e_adhar.delete(0,"end")

    def newuser_db():
        uname=e_name.get()
        umob=e_mob.get()
        umail=e_email.get()
        uadhar=e_adhar.get()
        ubal=0
        if uname=='' or umob=='' or umail=='' or uadhar=='':
            messagebox.showerror('New user',"Empty fields are not allowed")
        else:
            upass=''
            for i in range(3):
                i=random.randint(65,90)
                c=chr(i)
                j=random.randint(0,9)
                upass=upass+str(j)+c

        conobj=sqlite3.connect("bank.sqlite")
        curobj=conobj.cursor()
        curobj.execute('insert into users(users_name,users_pass,users_mob,users_email,users_bal,users_adhar,users_opendate) values(?,?,?,?,?,?,?)',(uname,upass,umob,umail,ubal,uadhar,date))
        conobj.commit()
        conobj.close

        conobj=sqlite3.connect("bank.sqlite")
        curobj=conobj.cursor()
        curobj.execute('select max(users_acno) from users')
        uacn=curobj.fetchone()[0]
        conobj.close()

        messagebox.showinfo('New User',f'ACN Created with Acno:{uacn} & PASS:{upass}')
        try:
            #code to sent email for new user
            con=gmail.GMail(email,apppass)
            utext=f'''Hello,{uname},
            Your account has been opened succesfully with ABC Bank
            Your Account No is {uacn}
            Your Password is {upass}

            Kindly change your password when you login to app

            Thanks
            ABC Bank Corp        
            '''
            msg=gmail.Message(to=umail,subject='Account opened successfully',text=utext)
            con.send(msg)
            messagebox.showinfo('New User','Mail sent successfully')
        except:
            messagebox.showerror('Network Problem','Something went wrong with network')

    btn_back=Button(frm,text='Back',font=('arial',15,'bold'),bd=4,command=back)
    btn_back.place(relx=0,rely=.0)

    btn_logout=Button(frm,text='Logout',font=('arial',15,'bold'),bd=4,command=logout)
    btn_logout.place(relx=.94,rely=.0)

    lbl_name=Label(frm,text="Name:",font=('arial',15,'bold'),bg='white')
    lbl_name.place(relx=.33,rely=.15)

    e_name=Entry(frm,font=('arial',15,'bold'),bd=4)
    e_name.place(relx=.4,rely=.15)
    e_name.focus()

    lbl_mob=Label(frm,text="Mob No:",font=('arial',15,'bold'),bg='white')
    lbl_mob.place(relx=.33,rely=.25)

    e_mob=Entry(frm,font=('arial',15,'bold'),bd=4)
    e_mob.place(relx=.4,rely=.25)

    lbl_email=Label(frm,text="Email ID:",font=('arial',15,'bold'),bg='white')
    lbl_email.place(relx=.33,rely=.35)

    e_email=Entry(frm,font=('arial',15,'bold'),bd=4)
    e_email.place(relx=.4,rely=.35)

    lbl_adhar=Label(frm,text="Adhar No:",font=('arial',15,'bold'),bg='white')
    lbl_adhar.place(relx=.33,rely=.45)

    e_adhar=Entry(frm,font=('arial',15,'bold'),bd=4)
    e_adhar.place(relx=.4,rely=.45)

    btn_submit=Button(frm,text='Submit',command=newuser_db,font=('arial',15,'bold'),bd=4)
    btn_submit.place(relx=.4,rely=.55)

    btn_reset=Button(frm,text='Reset',command=newuser_reset,font=('arial',15,'bold'),bd=4)
    btn_reset.place(relx=.48,rely=.55)


def deleteuser_screen():
    frm=Frame(win,highlightbackground='black',highlightthickness=1)
    frm.configure(bg='white')
    frm.place(relx=0,rely=.12,relwidth=1,relheight=.8)

    frm_title=Label(frm,text="Delete User Account",font=('arial',18,'bold'),bg='white',fg='green')
    frm_title.pack()

    def logout():
        frm.destroy()
        main_screen()

    def back():
        frm.destroy()
        welcome_admin_screen()

    def deleteuser_reset():
        e_acn.delete(0,"end")
        e_adhar.delete(0,"end")

    def delete():
        uacn=e_acn.get()
        uadhar=e_adhar.get()
        conobj=sqlite3.connect(database='bank.sqlite')
        curobj=conobj.cursor()
        curobj.execute('delete from users where users_acno=? and users_adhar=?',(uacn,uadhar))
        curobj.execute('delete from txn where txn_acno=?',(uacn,))
        conobj.commit()
        conobj.close()
        messagebox.showinfo("Delete User","Account Deleted")

    btn_back=Button(frm,text='Back',font=('arial',15,'bold'),bd=4,command=back)
    btn_back.place(relx=0,rely=.0)

    btn_logout=Button(frm,text='Logout',font=('arial',15,'bold'),bd=4,command=logout)
    btn_logout.place(relx=.94,rely=.0)

    lbl_acn=Label(frm,text="A/C No:",font=('arial',15,'bold'),bg='white')
    lbl_acn.place(relx=.33,rely=.15)

    e_acn=Entry(frm,font=('arial',15,'bold'),bd=4)
    e_acn.place(relx=.4,rely=.15)
    e_acn.focus()

    lbl_adhar=Label(frm,text="Adhar No:",font=('arial',15,'bold'),bg='white')
    lbl_adhar.place(relx=.33,rely=.25)

    e_adhar=Entry(frm,font=('arial',15,'bold'),bd=4)
    e_adhar.place(relx=.4,rely=.25)

    btn_submit=Button(frm,text='Submit',command=delete,font=('arial',15,'bold'),bd=4)
    btn_submit.place(relx=.4,rely=.35)

    btn_reset=Button(frm,text='Reset',command=deleteuser_reset,font=('arial',15,'bold'),bd=4)
    btn_reset.place(relx=.48,rely=.35)


def viewuser_screen():
    frm=Frame(win,highlightbackground='black',highlightthickness=1)
    frm.configure(bg='white')
    frm.place(relx=0,rely=.12,relwidth=1,relheight=.8)

    frm_title=Label(frm,text="View User Account",font=('arial',18,'bold'),bg='white',fg='green')
    frm_title.pack()

    def logout():
        frm.destroy()
        main_screen()

    def back():
        frm.destroy()
        welcome_admin_screen()

    def view():
        uacn=e_acn.get()

        conobj=sqlite3.connect(database='bank.sqlite')
        curobj=conobj.cursor()
        curobj.execute("select * from users where users_acno=?",(uacn,))
        tup=curobj.fetchone()
        conobj.close()
        if tup==None:
            messagebox.showerror("View","Account does not exist")
            return
        lbl_acn=Label(frm,text="A/C No:",font=('arial',14,'bold'),bg='white')
        lbl_acn.place(relx=.3,rely=.3)

        lbl_acn_val=Label(frm,text=f"{tup[0]}",font=('arial',14),bg='white')
        lbl_acn_val.place(relx=.38,rely=.3)

        lbl_name=Label(frm,text="Name:",font=('arial',14,'bold'),bg='white')
        lbl_name.place(relx=.55,rely=.3)
        
        lbl_name_val=Label(frm,text=f"{tup[1]}",font=('arial',14),bg='white')
        lbl_name_val.place(relx=.63,rely=.3)

        lbl_mob=Label(frm,text="Mobile No:",font=('arial',14,'bold'),bg='white')
        lbl_mob.place(relx=.3,rely=.4)
        
        lbl_mob_val=Label(frm,text=f"{tup[3]}",font=('arial',14),bg='white')
        lbl_mob_val.place(relx=.38,rely=.4)

        lbl_adhar=Label(frm,text="Adhar No:",font=('arial',14,'bold'),bg='white')
        lbl_adhar.place(relx=.55,rely=.4)
        
        lbl_adhar_val=Label(frm,text=f"{tup[6]}",font=('arial',14),bg='white')
        lbl_adhar_val.place(relx=.63,rely=.4)

        lbl_open=Label(frm,text="Open Date:",font=('arial',14,'bold'),bg='white')
        lbl_open.place(relx=.3,rely=.5)
        
        lbl_open_val=Label(frm,text=f"{tup[7]}",font=('arial',14),bg='white')
        lbl_open_val.place(relx=.38,rely=.5)

        lbl_bal=Label(frm,text="Balance:",font=('arial',14,'bold'),bg='white')
        lbl_bal.place(relx=.55,rely=.5)
        
        lbl_bal_val=Label(frm,text=f"{tup[5]}",font=('arial',14),bg='white')
        lbl_bal_val.place(relx=.63,rely=.5)


    btn_back=Button(frm,text='Back',font=('arial',15,'bold'),bd=4,command=back)
    btn_back.place(relx=0,rely=.0)

    btn_logout=Button(frm,text='Logout',font=('arial',15,'bold'),bd=4,command=logout)
    btn_logout.place(relx=.94,rely=.0)

    lbl_acn=Label(frm,text="A/C No:",font=('arial',15,'bold'),bg='white')
    lbl_acn.place(relx=.35,rely=.15)

    e_acn=Entry(frm,font=('arial',15,'bold'),bd=4)
    e_acn.place(relx=.42,rely=.15)
    e_acn.focus()

    btn_search=Button(frm,text='Search',command=view,font=('arial',15,'bold'),bd=4)
    btn_search.place(relx=.58,rely=.15,relheight=.05)


def welcome_user_screen():
    frm=Frame(win,highlightbackground='black',highlightthickness=1)
    frm.configure(bg='white')
    frm.place(relx=0,rely=.12,relwidth=1,relheight=.8)
    
    screen_title="User Home Screen"
    frm_title=Label(frm,text=screen_title,font=('arial',18,'bold'),bg='white',fg='green')
    frm_title.pack()

    lbl_welcome=Label(frm,text=f"Welcome,{welcome_user}",font=('arial',15,'bold'),bg='white',fg='green')
    lbl_welcome.place(relx=0,rely=0)

    def logout():
        frm.destroy()
        main_screen()

    def details_screen():
        screen_title="User Details Screen"
        frm_title.configure(text=screen_title)

        ifrm=Frame(frm,highlightbackground='black',highlightthickness=1)
        ifrm.configure(bg='powder blue')
        ifrm.place(relx=.21,rely=.13,relwidth=.6,relheight=.7)
   
        conobj=sqlite3.connect("bank.sqlite")
        curobj=conobj.cursor()
        curobj.execute("select * from users where users_acno=?",(user_acno,))
        tup=curobj.fetchone()
        conobj.close()
        
        lbl_acn=Label(ifrm,text="A/C No:",font=('arial',15,'bold'),bg='powder blue')
        lbl_acn.place(relx=.1,rely=.1)

        lbl_acn_val=Label(ifrm,text=f"{tup[0]}",font=('arial',14,'bold'),bg='white')
        lbl_acn_val.place(relx=.22,rely=.1)

        lbl_name=Label(ifrm,text="Name:",font=('arial',15,'bold'),bg='powder blue')
        lbl_name.place(relx=.6,rely=.1)
        
        lbl_name_val=Label(ifrm,text=f"{tup[1]}",font=('arial',14,'bold'),bg='white')
        lbl_name_val.place(relx=.72,rely=.1)

        lbl_mob=Label(ifrm,text="Mobile No:",font=('arial',15,'bold'),bg='powder blue')
        lbl_mob.place(relx=.1,rely=.3)
        
        lbl_mob_val=Label(ifrm,text=f"{tup[3]}",font=('arial',14,'bold'),bg='white')
        lbl_mob_val.place(relx=.22,rely=.3)

        lbl_adhar=Label(ifrm,text="Adhar No:",font=('arial',15,'bold'),bg='powder blue')
        lbl_adhar.place(relx=.6,rely=.3)
        
        lbl_adhar_val=Label(ifrm,text=f"{tup[6]}",font=('arial',14,'bold'),bg='white')
        lbl_adhar_val.place(relx=.72,rely=.3)

        lbl_open=Label(ifrm,text="Open Date:",font=('arial',15,'bold'),bg='powder blue')
        lbl_open.place(relx=.1,rely=.5)
        
        lbl_open_val=Label(ifrm,text=f"{tup[7]}",font=('arial',14,'bold'),bg='white')
        lbl_open_val.place(relx=.22,rely=.5)

        lbl_bal=Label(ifrm,text="Balance:",font=('arial',15,'bold'),bg='powder blue')
        lbl_bal.place(relx=.6,rely=.5)
        
        lbl_bal_val=Label(ifrm,text=f"{tup[5]}",font=('arial',14,'bold'),bg='white')
        lbl_bal_val.place(relx=.72,rely=.5)


    def deposit_screen():
        screen_title="User Deposit Screen"
        frm_title.configure(text=screen_title)

        def deposit():
            uamt=int(e_amt.get())
            conobj=sqlite3.connect(database='bank.sqlite')
            curobj=conobj.cursor()
            curobj.execute('update users set users_bal=users_bal+? where users_acno=?',(uamt,user_acno))
            conobj.commit()
            conobj.close()

            conobj=sqlite3.connect(database='bank.sqlite')
            curobj=conobj.cursor()
            curobj.execute('select users_bal from users where users_acno=?',(user_acno,))
            ubal=curobj.fetchone()[0]
            conobj.close()

            conobj=sqlite3.connect(database='bank.sqlite')
            curobj=conobj.cursor()
            curobj.execute('insert into txn(txn_acno,txn_type,txn_amt,txn_bal,txn_date) values(?,?,?,?,?)',(user_acno,'Cr',uamt,ubal,date))
            conobj.commit()
            conobj.close()

            messagebox.showinfo("Deposit",f"{uamt} deposited,Updated Bal:{ubal}")


        ifrm=Frame(frm,highlightbackground='black',highlightthickness=1)
        ifrm.configure(bg='powder blue')
        ifrm.place(relx=.21,rely=.13,relwidth=.6,relheight=.7)
   
        lbl_amt=Label(ifrm,text="Amount:",font=('arial',15,'bold'),bg='powder blue')
        lbl_amt.place(relx=.2,rely=.1)

        e_amt=Entry(ifrm,font=('arial',15,'bold'),bd=4)
        e_amt.place(relx=.3,rely=.1)
        e_amt.focus()

        btn_submit=Button(ifrm,text='Deposit',command=deposit,font=('arial',15,'bold'),bd=4)
        btn_submit.place(relx=.35,rely=.2)


    def withdraw_screen():
        screen_title="User withdraw Screen"
        frm_title.configure(text=screen_title)

        ifrm=Frame(frm,highlightbackground='black',highlightthickness=1)
        ifrm.configure(bg='powder blue')
        ifrm.place(relx=.21,rely=.13,relwidth=.6,relheight=.7)
    
        def withdraw():
            uamt=int(e_amt.get())

            conobj=sqlite3.connect(database='bank.sqlite')
            curobj=conobj.cursor()
            curobj.execute('select users_bal from users where users_acno=?',(user_acno,))
            ubal=curobj.fetchone()[0]
            conobj.close()
            if ubal>uamt:
                conobj=sqlite3.connect(database='bank.sqlite')
                curobj=conobj.cursor()
                curobj.execute('update users set users_bal=users_bal-? where users_acno=?',(uamt,user_acno,))
                conobj.commit()
                conobj.close()

                conobj=sqlite3.connect(database='bank.sqlite')
                curobj=conobj.cursor()
                curobj.execute('insert into txn(txn_acno,txn_type,txn_amt,txn_bal,txn_date) values(?,?,?,?,?)',(user_acno,'Dr',uamt,ubal-uamt,date))
                conobj.commit()
                conobj.close()

                messagebox.showinfo("Withdraw",f"{uamt} withdrawn,Updated Bal:{ubal-uamt}")
            else:
                messagebox.showerror("Withdraw",f"Insufficient Bal:{ubal}")


        lbl_amt=Label(ifrm,text="Amount:",font=('arial',15,'bold'),bg='powder blue')
        lbl_amt.place(relx=.2,rely=.1)

        e_amt=Entry(ifrm,font=('arial',15,'bold'),bd=4)
        e_amt.place(relx=.3,rely=.1)
        e_amt.focus()

        btn_submit=Button(ifrm,text='Withdraw',command=withdraw,font=('arial',15,'bold'),bd=4)
        btn_submit.place(relx=.35,rely=.2)


    def update_screen():
        screen_title="User Update Screen"
        frm_title.configure(text=screen_title)

        def update_db():
            uname=e_name.get()
            upass=e_pass.get()
            umob=e_mob.get()
            uemail=e_email.get()
            conobj=sqlite3.connect("bank.sqlite")
            curobj=conobj.cursor()
            curobj.execute('update users set users_pass=?,users_mob=?,users_email=? where users_acno=?',(upass,umob,uemail,user_acno))
            conobj.commit()
            conobj.close()
            messagebox.showinfo("Update Details","Updated")
            try:
                #code to sent email for update details
                con=gmail.GMail(email,apppass)
                utext=f'''Hello,{uname},
                Your account has been Updated succesfully with ABC Bank
                Your Updated Password is:{upass}
                Your Updated Mobile no is:{umob}

                Thanks
                ABC Bank Corp        
                '''
                msg=gmail.Message(to=uemail,subject='Account Updated',text=utext)
                con.send(msg)
                messagebox.showinfo('Update','Mail sent successfully')
            except:
                messagebox.showerror('Network Problem','Something went wrong with network')

        ifrm=Frame(frm,highlightbackground='black',highlightthickness=1)
        ifrm.configure(bg='powder blue')
        ifrm.place(relx=.21,rely=.13,relwidth=.6,relheight=.7)
    
        lbl_name=Label(ifrm,text="Name:",font=('arial',15,'bold'),bg='powder blue')
        lbl_name.place(relx=.2,rely=.1)

        e_name=Entry(ifrm,font=('arial',15,'bold'),bd=4)
        e_name.place(relx=.35,rely=.1)
        e_name.focus()
        
        lbl_pass=Label(ifrm,text="Password:",font=('arial',15,'bold'),bg='powder blue')
        lbl_pass.place(relx=.2,rely=.25)

        e_pass=Entry(ifrm,font=('arial',15,'bold'),bd=4)
        e_pass.place(relx=.35,rely=.25)

        lbl_mob=Label(ifrm,text="Mobile:",font=('arial',15,'bold'),bg='powder blue')
        lbl_mob.place(relx=.2,rely=.4)

        e_mob=Entry(ifrm,font=('arial',15,'bold'),bd=4)
        e_mob.place(relx=.35,rely=.4)

        lbl_email=Label(ifrm,text="Email:",font=('arial',15,'bold'),bg='powder blue')
        lbl_email.place(relx=.2,rely=.55)

        e_email=Entry(ifrm,font=('arial',15,'bold'),bd=4)
        e_email.place(relx=.35,rely=.55)

        btn_submit=Button(ifrm,text='Submit',command=update_db,font=('arial',15,'bold'),bd=4)
        btn_submit.place(relx=.42,rely=.65)

        conobj=sqlite3.connect("bank.sqlite")
        curobj=conobj.cursor()
        curobj.execute("select users_name,users_pass,users_mob,users_email from users where users_acno=?",(user_acno,))
        tup=curobj.fetchone()
        conobj.close()

        e_name.insert(0,tup[0])
        e_pass.insert(0,tup[1])
        e_mob.insert(0,tup[2])
        e_email.insert(0,tup[3])

        

    def transfer_screen():
        screen_title="User Transfer Screen"
        frm_title.configure(text=screen_title)

        ifrm=Frame(frm,highlightbackground='black',highlightthickness=1)
        ifrm.configure(bg='powder blue')
        ifrm.place(relx=.21,rely=.13,relwidth=.6,relheight=.7)
   
        def transfer():
            uamt=int(e_amt.get())
            utoacn=int(e_To.get())

            conobj=sqlite3.connect(database='bank.sqlite')
            curobj=conobj.cursor()
            curobj.execute('select * from users where users_acno=?',(utoacn,))
            tup=curobj.fetchone()
            conobj.close()
            if utoacn==None:
                messagebox.showerror("Transfer","Invalid To ACN")
            else:
                conobj=sqlite3.connect(database='bank.sqlite')
                curobj=conobj.cursor()
                curobj.execute('select users_bal from users where users_acno=?',(user_acno,))
                ubal=curobj.fetchone()[0]
                conobj.close()
            if ubal>uamt:
                conobj=sqlite3.connect(database='bank.sqlite')
                curobj=conobj.cursor()
                curobj.execute('update users set users_bal=users_bal-? where users_acno=?',(uamt,user_acno,))
                curobj.execute('update users set users_bal=users_bal+? where users_acno=?',(uamt,utoacn,))
                conobj.commit()
                conobj.close()

                conobj=sqlite3.connect(database='bank.sqlite')
                curobj=conobj.cursor()
                curobj.execute('insert into txn(txn_acno,txn_type,txn_amt,txn_bal,txn_date) values(?,?,?,?,?)',(user_acno,'Dr',uamt,ubal-uamt,date))
                curobj.execute('insert into txn(txn_acno,txn_type,txn_amt,txn_bal,txn_date) values(?,?,?,?,?)',(utoacn,'Cr',uamt,ubal+uamt,date))
               
                conobj.commit()
                conobj.close()

                messagebox.showinfo("Transfer",f"{uamt} transfer,Updated Bal:{ubal-uamt}")
            else:
                messagebox.showerror("Transfer",f"Insufficient Bal:{ubal}")

        lbl_To=Label(ifrm,text="To:",font=('arial',15,'bold'),bg='powder blue')
        lbl_To.place(relx=.2,rely=.1)

        e_To=Entry(ifrm,font=('arial',15,'bold'),bd=4)
        e_To.place(relx=.3,rely=.1)
        e_To.focus()

        lbl_amt=Label(ifrm,text="Amount:",font=('arial',15,'bold'),bg='powder blue')
        lbl_amt.place(relx=.2,rely=.3)

        e_amt=Entry(ifrm,font=('arial',15,'bold'),bd=4)
        e_amt.place(relx=.3,rely=.3)

        btn_submit=Button(ifrm,text='Send',command=transfer,font=('arial',15,'bold'),bd=4)
        btn_submit.place(relx=.4,rely=.4)



    def txn_history_screen():
        screen_title="User Txn History Screen"
        frm_title.configure(text=screen_title)

        ifrm=Frame(frm,highlightbackground='black',highlightthickness=1)
        ifrm.configure(bg='powder blue')
        ifrm.place(relx=.21,rely=.13,relwidth=.6,relheight=.7)
   
        data={}
        conobj=sqlite3.connect(database='bank.sqlite')
        curobj=conobj.cursor()
        curobj.execute("select * from txn where txn_acno=?",(user_acno,))
        tups=curobj.fetchall()
        i=1
        for tup in tups:
            data[str(i)]={'Txn Amt':tup[3],'Txn Type':tup[2],'From/To Acn':tup[1],'Updated Bal':tup[4],'Txn Date':tup[5],'Txn Id':tup[0]}
            i+=1
        model = TableModel()
        model.importDict(data)

        table_frm=Frame(ifrm)
        table_frm.place(relx=.2,rely=.2,relwidth=.4,relheight=.4)

        table = TableCanvas(ifrm,model=model,editable=False)
        table.show() 

    def update_picture():
        img_path=filedialog.askopenfilename()
        shutil.copy(img_path,f'{user_acno}.png')
        

        profile_img=Image.open(f'{user_acno}.png').resize((200,100))
        bitmap_img=ImageTk.PhotoImage(profile_img,master=win)

        lbl_img=Label(win,image=bitmap_img)
        lbl_img.image=bitmap_img

        lbl_img.place(relx=0.01,rely=.2,relheight=.120,relwidth=.12)

    btn_logout=Button(frm,text='Logout',font=('arial',15,'bold'),bd=4,command=logout)
    btn_logout.place(relx=.94,rely=.0)

    if os.path.exists(f'{user_acno}.png'):
        profile_img=Image.open(f'{user_acno}.png').resize((200,100))
    else:
         profile_img=Image.open("default.png").resize((200,100))
    
    bitmap_img=ImageTk.PhotoImage(profile_img,master=win)

    lbl_img=Label(win,image=bitmap_img)
    lbl_img.image=bitmap_img
    lbl_img.place(relx=0.01,rely=.2,relheight=.120,relwidth=.12)

    btn_profile_update=Button(frm,text='Update Picture',command=update_picture,font=('arial',14,'bold'))
    btn_profile_update.place(relx=.01,rely=.3)

    btn_details=Button(frm,text='Check Details',command=details_screen,font=('arial',15,'bold'),bd=4,fg='black',bg='sky blue')
    btn_details.place(relx=.0,rely=.4,relwidth=.15)

    btn_deposit=Button(frm,text='Deposit',command=deposit_screen,font=('arial',15,'bold'),bd=4,fg='black',bg='sky blue')
    btn_deposit.place(relx=.0,rely=.5,relwidth=.15)

    btn_withdraw=Button(frm,text='Withdraw',command=withdraw_screen,font=('arial',15,'bold'),bd=4,fg='black',bg='sky blue')
    btn_withdraw.place(relx=.0,rely=.6,relwidth=.15)

    btn_update=Button(frm,text='Update',command=update_screen,font=('arial',15,'bold'),bd=4,fg='black',bg='sky blue')
    btn_update.place(relx=.0,rely=.7,relwidth=.15)

    btn_transfer=Button(frm,text='Transfer',command=transfer_screen,font=('arial',15,'bold'),bd=4,fg='black',bg='sky blue')
    btn_transfer.place(relx=.0,rely=.8,relwidth=.15)

    btn_txn=Button(frm,text='Transactions',command=txn_history_screen,font=('arial',15,'bold'),bd=4,fg='black',bg='sky blue')
    btn_txn.place(relx=.0,rely=.9,relwidth=.15)



main_screen()   
win.mainloop()
