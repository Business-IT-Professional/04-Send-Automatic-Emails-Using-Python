# import smtplib

# def func():
#     recipient_name = input ("enter the recipient name :")
#     recipient_address = input("Enter the recipient email :")
#     sender ="scornabion1@gmail.com"
#     m_s = smtplib.SMTP("smtp.gmail.com", 587)
#     m_s.starttls()
#     m_s.login(sender, "jxvn zriw zejr mxwf")
#     m_s.sendmail(sender, recipient_address,"Hi! Nabeel, How are you doing?")
#     print("Email Successfully sent")
# func()


#password authenticator, email automation, mean, mode, and median, number guessing game

#Email Automation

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