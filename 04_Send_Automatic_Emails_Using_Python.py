import smtplib

def func():
    recipient_name = input ("enter the recipient name :")
    recipient_address = input("Enter the recipient email :")
    sender ="scornabion1@gmail.com"
    m_s = smtplib.SMTP("smtp.gmail.com", 587)
    m_s.starttls()
    m_s.login(sender, "jxvn zriw zejr mxwf")
    m_s.sendmail(sender, recipient_address,"Hi! Nabeel, How are you doing?")
    print("Email Successfully sent")
func()


# # #password authenticator, email automation, mean, mode, and median, number guessing game

# # #Email Automation

# # #1. Creating the enviromental variable in order to hide the sensitive value in a variable:-

# # #first: pip install python-dotenv --> it is to install the packages related to the variable
# # #second: from dotenv import load_dotenv --> to import the fuction from dotenv lib to load the variable from .env file
# # #third: import os --> the operating system library to communicate directly with the os of the system like windows.
# # #fourth: load_dotenv() --> to load the value of the variable from the .env file and put in to the computer's temporary enviroment variable.
# # #fifth: os.getenv() --> reaches : Reaches into your operating system's environment variables, grabs the value stored under "APP_PASSWORD",
# # # and brings it into our Python code working enviroment.

import smtplib
import os
from dotenv import load_dotenv
load_dotenv()
pass_word = os.getenv("APP_PASSWORD")

def auto_mail ():

    s_name = input ("Enter the name of sender:")
    s_mail = input("Enter the sender's email address:")

    r_name = input("Enter the name of recipient:")
    r_mail = input("Enter the recipient's email address:")
    info = (f'''Hi! {r_name} welcome, we are pleased to annouced that you won $2 billion, are you want
            to proceed further wtith us for the sake of verification?''')
    co_1 = smtplib.SMTP("smtp.gmail.com", 587)
    co_1.starttls()
    co_1.login(s_mail, pass_word)
    co_1.sendmail(s_mail, r_mail, info)
    print("Emial successfully sent!")
auto_mail()



#Automating the Email by using the enviromental variables as well
import os
from dotenv import load_dotenv
import smtplib

load_dotenv()
password_ii = os.getenv("APP_PASSWORD")

def automate_email():
    recipient_name = input("Enter the Recipient Name:")
    recipient_email = input("Enter the Recipient Email:")

    sender_name = input("Enter the Sender Name:")
    sender_email = input("Enter the Sender Email")

    mail = (f'''Hi! {recipient_name}, it's good to see you, I am {sender_name} hope so you are doing well and amazed to 
            in your adventureous life that you ar eexperiencing. Hoping to meet later in life again''')


    connect_i = smtplib.SMTP("smtp.gmail.com", 587)
    connect_i.starttls()
    connect_i.login(sender_email, password_ii)

    connect_i.sendmail(sender_email,recipient_email, mail)
    print("Email sent successfully!")

automate_email()




