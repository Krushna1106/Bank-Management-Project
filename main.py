import json   #Java Script Object Notation File
import random
import string
import os
from pathlib import Path

 
class Bank :
    database = 'data.json'
    data = []

    try :
        if Path(database).exists():
            with open(database) as kp :
                data = json.loads(kp.read())       # in data attribute the information or data present in data.json is loaded 
        else:
            print("No Such File Exists.")
    except Exception as err :
        print(f"An Error Occured {err}")


    @classmethod
    def __update(cls):
        with open(cls.database ,'w') as fs:
            fs.write(json.dumps(Bank.data))


    @classmethod
    def __accountnumbergenerator(cls):
        first = 'KRUS'
        mid = '0'
        last = ''.join(random.choices(string.ascii_uppercase + string.digits,k=5))
        total = first + mid + last
        return(total)

    def Createaccount(self):
        details = {
            "Name" : input("Enter Your Name : "),
            "Age"  : int(input("Enter Your Age : ")),
            "Email": input("Enter Your Email ID : "),
            "Pin"  : int(input("Generate a 4 Digit Pin : ")),
            "AccountNo" : Bank.__accountnumbergenerator() ,
            "Balance" : 0
        }

        if details['Age'] < 18 or len(str(details['Pin'])) != 4:
            print("Sorry You Cannot Create a Bank Account")
        else:
            print("Account Created Sucessfully.")
            for i in details:
                print(f"{i} : {details[i]}")
            print("Please Notedown Your Account Number !")

            Bank.data.append(details)
            Bank.__update()
    
    def Acc_Details(self):
        accountnumber = input("Enter Your Account Number : ")
        pin = int(input("Enter The 4 Digit Pin : "))

        userdata = [i for i in Bank.data if i['AccountNo']== accountnumber and i['Pin']== pin]

        if userdata == False:
            print("No Such Data Exists")
        else :
            print("Your Details Are : \n \n \n \n")
            for i in userdata[0]:
                print(f"{i} : {userdata[0][i]}")

    def Update_Details(self):
        accountnumber = input("Enter Your Account Number : ")
        pin = int(input("Enter The 4 Digit Pin : "))

        userdata = [i for i in Bank.data if i['AccountNo']== accountnumber and i['Pin']== pin]

        if userdata == False:
            print("No Such User Found.")
        else:
            print("You Cannot Change The Age,Account Number and Balance.")
            print("Fill The Details For Change Or Leave It Empty If No Change.")
            
            newdata = {
                "Name" : input("Enter The New Name or Press Enter : "),
                "Email": input("Enter New Email Or Press Enter : "),
                "Pin"  : input("Enter The New Pin or Press Enter : ")
            }

            if newdata["Name"] == "":
                newdata["Name"] = userdata[0]['Name']
            if newdata["Email"] == "":
                newdata["Email"] = userdata[0]['Email']
            if newdata["Pin"] == "":
                newdata["Pin"] = userdata[0]['Pin']

            newdata['Age'] = userdata[0]['Age']

            newdata['AccountNo'] = userdata[0]['AccountNo']
            newdata['Balance'] = userdata[0]['Balance']

            if type(newdata['Pin']) == str:
                newdata['Pin'] = int(newdata['Pin'])

            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newdata[i]

            Bank.__update()
            print("Detail Updated Sucessfully.")


    def Deposite_Money(self):
        accountnumber = input("Enter Your Account Number : ")
        pin = int(input("Enter Your 4 Digit Pin : "))
        
        userdata = [i for i in Bank.data if i['AccountNo']== accountnumber and i['Pin']== pin ]
        # first i is our extracted data
        if userdata == False:
            print("The Data Does Not Exists.")
        else:
            amount = int(input("Enter The Amount To Deposite : "))
            if amount > 10000 or amount < 0 :
                print("Sorry Amount Is Too Much You Can Deposite Below 10,000 and Above 0")
            else:
                # print(userdata)        [{}]     [{'Name': 'Krush', 'Age': 24, 'Email': 'jhkkg', 'Pin': 2589, 'AccountNo': 'KRUS0H0786', 'Balance': 0}]
                userdata[0]['Balance'] += amount   # in userdata list we had choosed the 0th order dict and in that dictionary we choosed 'Balance'.
                Bank.__update()
                print("Amount Deposited Sucessfully.")


    def Withdraw_Amount(self):
        accountnumber = input("Enter Your Account Number : ")
        pin = int(input("Enter 4 Digit Pin : "))

        userdata = [i for i in Bank.data if i['AccountNo']== accountnumber and i['Pin']== pin]
        if userdata == False:
            print("The Data Does Not Exists.")
        else:
            amount = int(input("Enter The Amount To Withdraw : "))
            if userdata[0]['Balance'] < amount:
                print("You Do Not Have Sufficient Balance in Your Account")
            else:
                userdata[0]['Balance'] -= amount
                Bank.__update()
                print("Amount Withdrawed Sucessfully.")

    def Delete_Account(self):
        accountnumber = input("Enter Your Account Number : ")
        pin = int(input("Enter 4 Digit Pin : "))

        userdata = [i for i in Bank.data if i['AccountNo'] == accountnumber and i['Pin']== pin]
        if not userdata:
            print("No File Exists")
        else:
            check = input("Confirm Your Account Deletion By Pressing 'D' or Press 'N' To Cancel : ")
            if check == "N" or check == "n":
                print("Passed")
            elif check == "D" or check == "d":
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("Account Deleted Sucessfully")
                Bank.__update()
            else:
                print("Wrong Input.")









user = Bank()
print("1). Create an Account\n"
      "2). Account Details \n"
      "3). Update Bank Details \n"
      "4). Deposite Money \n"
      "5). Withdraw Money \n"
      "6). Delete Bank Account")

res = int(input("Choose Your Operation From Above [1-4] = "))

if res == 1:
    user.Createaccount()

if res == 2:
    user.Acc_Details()

if res == 3 :
    user.Update_Details()

if res == 4 :
    user.Deposite_Money()

if res == 5 :
    user.Withdraw_Amount()
    
if res == 6 :
    user.Delete_Account()
