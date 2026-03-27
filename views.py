from django.shortcuts import render

# ✅ Your class
class Bankaccount():
    def __init__(self, acc_no, name, balance=1000):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        
    def deposit(self, amt):
        if amt > 0:
            self.balance += amt
            return f"Deposited successfully. Balance: {self.balance}"
        return "Invalid amount"

    def withdraw(self, amt):
        if amt <= self.balance:
            self.balance -= amt
            return f"Withdraw successful. Balance: {self.balance}"
        return "Insufficient balance"


# ✅ store accounts
accounts = []


# ✅ HOME (no logic needed)
def home(request):
    return render(request, 'home.html')


# ✅ CREATE ACCOUNT (ADD LOGIC HERE)
def create(request):
    message = ""

    if request.method == "POST":   # 🔥 LOGIC STARTS HERE
        acc_no = int(request.POST.get("acc_no"))
        name = request.POST.get("name")

        acc = Bankaccount(acc_no, name)
        accounts.append(acc)

        message = "Account created successfully with balance 1000!"

    return render(request, 'create.html', {"message": message})


# ✅ DEPOSIT (ADD LOGIC HERE)
def deposit(request):
    message = ""

    if request.method == "POST":
        acc_no = int(request.POST.get("acc_no"))
        amount = int(request.POST.get("amount"))

        for acc in accounts:
            if acc.acc_no == acc_no:
                message = acc.deposit(amount)
                break
        else:
            message = "Account not found"

    return render(request, 'deposit.html', {"message": message})


# ✅ WITHDRAW (ADD LOGIC HERE)
def withdraw(request):
    message = ""

    if request.method == "POST":
        acc_no = int(request.POST.get("acc_no"))
        amount = int(request.POST.get("amount"))

        for acc in accounts:
            if acc.acc_no == acc_no:
                message = acc.withdraw(amount)
                break
        else:
            message = "Account not found"

    return render(request, 'withdraw.html', {"message": message})