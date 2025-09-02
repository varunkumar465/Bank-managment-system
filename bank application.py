class sbibank():
    IFSCCODE="SBIN00N123"
    location="banglore"
    def __init__ (self,name,mobno,adhaar,bal,pin):
        self.name   = name
        self.mobno  = mobno
        self.adhaar = adhaar
        self.bal    = bal
        self.pin    = pin
    def enterpin(self):
        count=3
        while count>0:
            print("no of attempts are",count)
            if self.pin==int(input("enter the password")):
                return True
                
            else:
                print("invalid pin")
                print("try again")
                count-=1
        else:
            print("no of attempts exceeds")
            
    def withdraw(self):
        if self.enterpin():
            amount=int(input("enter amount to with draw :-"))
            if amount<=self.bal:
                if 500<=amount<=20000:
                    if amount%100==0:
                        print("amount debited")
                        availablebal=self.bal-amount
                        print("available balence =",availablebal)
                    else:
                        print("enter the amount in multiples of hundred")
                else:
                    print("amount invalid")
            else:
                print("insuffecient balence")
        else:
            print("invalid pin")
    def deposit(self):
        if self.enterpin():
            money=int(input("enter the money to credit:-"))
            if 500<=money<=20000:
                if money%100==0:
                    print("amount is credited to your account")
                    availablebal=self.bal+money
                    print("available balence=",availablebal)
                else:
                    print("enter the money in multiples of hundred")
            else:
                print("amount invalid")
        else:
            print("invalid pin")
    def loan(self):
        if self.enterpin():
            loanamount=int(input("enter the loan amount u need:-"))
            if 1000<=loanamount<=1000000:
                print("rate of interest=10%")
                print("montly intrest is =" ,loanamount*10//100)
                availablebal=self.bal+loanamount
                print("available balance=",availablebal)
            else:
                print("invalid amount")
        else:
             print("invalid pin")
    def checkbalence(self):
        if self.enterpin():
            print("available balence=",self.bal)
        else:
            print("invalid pin")
    def pinchange(self):
        if self.pin==int(input("enter the old pin")):
            newpin=int(input('enter new pin:'))
            self.pin=newpin
            print("pin changed")
        else:
            print("invalid pin")
        
       
cust1=sbibank('varun',9581231170,631158764455,5000000,9999)
cust2=sbibank('chinna',9985054242,99999999,1000000,4242)
cust3=sbibank('vanu',7989011230,888888888,5000000,9581)
#cust4=sbibank(input('enter new account menber'),int(input('enter new account menber')),int(input('enter new account menber')),int(input('enter new account menber')))
#print(cust4.name)
#print(cust1.name)
#cust1.checkbalence()
#cust1.deposit()
#cust1.withdraw()
#cust1.pinchange()
#cust3.checkbalence()
#cust1.pinchange()
#cust2.deposit()
cust1.withdraw()
