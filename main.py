import json
import random
import string
from pathlib import Path 



class Bank:
    database='data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("no such file exist")
    except Exception as err:
        print(f"an exception ocuured as {err}")
    @classmethod
    def __update(cls):
        with open (cls.database,'w') as fs:
            fs.write(json.dumps(Bank.data))


    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters,k=3)
        num = random.choices(string.digits,k=3)
        spchar = random.choices("!@#$%^&*",k=1)
        id = alpha+num+spchar
        random.shuffle(id)
        return"".join(id)

    def Createaccount(self):
        info = {
            "name": input("Tell your name:-"),
            "age": int(input("Tell youe age:-")),
            "email": input("Enter your email:-"),
            "pin":int(input("Tell your 4 number pin:-")),
            "accountNo":Bank.__accountgenerate(),
            "balance": 0
        }
        if info['age']<18 or len(str(info['pin']))!=4:
            print("sorry you can not create your account")
        else:
            print("account has been created successfully.")
            for i in info:
                print(f"{i}:{info[i]}")
            print("please note your account number")
            

            Bank.data.append(info)
            Bank.__update()


    def Depositmoney(self):
        accnumber = input("please tell ypur acc number:-")
        pin = int(input("please tell your pin:-"))

        userdata = [i for i in Bank.data if i['accountNo']== accnumber and i['pin']==pin]

        if userdata == False:
            print("sorry no data found")
        else:
            amount = int(input("how much amount you want to deposit:-"))
            if amount > 10000 or amount <0:
                print("sorry amount is to much you can deposit below 10k and above 0")
            else:
                
                userdata [0]['balance']+= amount
                Bank.__update()
                print("Amount is deposited successfully")

    def Withdrawmoney(self):
        accnumber = input("please tell ypur acc number:-")
        pin = int(input("please tell your pin:-"))

        userdata = [i for i in Bank.data if i['accountNo']== accnumber and i['pin']==pin]

        if userdata == False:
            print("sorry no data found")
        else:
            amount = int(input("how much amount you want to withdraw:-"))
            if userdata[0]['balance'] < amount:
                print("sorry ypu dont have that much mopney")
            else:
                
                userdata [0]['balance']-= amount
                Bank.__update()
                print("Amount withdrew successfully")

    def showdetails(self):
        accnumber = input("please tell ypur acc number:-")
        pin = int(input("please tell your pin:-"))

        userdata = [i for i in Bank.data if i['accountNo']== accnumber and i['pin']==pin]
        print("your information are\n")
        for i in userdata[0]:
            print(f"{i}:{userdata[0][i]}")

    def updatedetails(self):
        accnumber = input("please tell ypur acc number:-")
        pin = int(input("please tell your pin:-"))

        userdata = [i for i in Bank.data if i['accountNo']== accnumber and i['pin']==pin]
        if userdata==False:
            print("no such user found")
        else:
            print("you can not change the age,accnumber,balance")
            print("fill the details for change or leave empty")

            newdata ={
                "name":input("please tell new name or press enter:-"),
                "email":input("please enter new email or press enter:-"),
                "pin":input("enter new pin or press enter to skip:-")
            }

            if newdata["name"]== "":
                newdata["name"]=userdata[0]['name']
            if newdata["email"]== "":
                newdata["email"]=userdata[0]['email']
            if newdata["pin"]== "":
                newdata["pin"]=userdata[0]['pin']
            
            newdata['age']=userdata[0]['age']
            newdata['accountNo']=userdata[0]['accountNo']
            newdata['balance']=userdata[0]['balance']

            if type(newdata['pin'])==str:
                newdata["pin"]=int(newdata["pin"])

            for i in newdata:
                if newdata[i]==userdata[0][i]:
                    continue
                else:
                    userdata[0][i]=newdata[i]
            Bank.__update()
            print("details updated successfully")
    
    def delete(self):
        accnumber = input("please tell ypur acc number:-")
        pin = int(input("please tell your pin:-"))

        userdata = [i for i in Bank.data if i['accountNo']== accnumber and i['pin']==pin]
        if userdata==False:
            print("no such data exist")
        else:
            check=input("press y if you want to delet the accout or press n:-")
            if check=='n'or check=="N":
                print("bypassed")
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("account deleted successfully")
                Bank.__update()


user=Bank()
print("press 1 for creating account")
print("press 2 for deposting the money")
print("press 3 for withdrawing the money")
print("press 4 for details")
print("press 5 for updating the details")
print("press 6 for deleting the account")

check=int(input("tell your response:="))

if check == 1:
    user.Createaccount()

if check==2:
    user.Depositmoney()

if check==3:
    user.Withdrawmoney()

if check==4:
    user.showdetails()

if check == 5:
    user.updatedetails()

if check==6:
    user.delete()
