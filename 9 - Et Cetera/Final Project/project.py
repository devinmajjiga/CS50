import sys
import csv
import os
import datetime
import pwinput


DATE = datetime.date.today()
LEVELS = {
    "Bronze": 100,
    "Silver": 1000,
    "Gold": 100000,
    "Diamond": 1000000,
    "Platinum": float("inf")
    }
INTEREST = {
    "Bronze": 1.001,
    "Silver": 1.005,
    "Gold": 1.01,
    "Diamond": 1.02,
    "Platinum": 1.05
    }
user_data = "user_data.csv"


class Account:
    def __init__(self, capacity=100):
        self.capacity = capacity
        self.balance = 0


    def __str__(self):
        return(f"Balance: ${self.balance:,.2f}")


    def deposit(self, deposit):
        space = self.capacity - self.balance
        if type(deposit) != float and type(deposit) != int:
            raise ValueError("Deposit value is not a number")
        if deposit > space:
            raise ValueError("Deposit value is greater than available space")
        if deposit < 0:
            raise ValueError("Deposit value is negative")
        self.balance = self.balance + deposit


    def withdraw(self, withdrawal):
        if type(withdrawal) != float and type(withdrawal) != int:
            raise ValueError("Withdrawal value is not a number")
        if withdrawal > self.balance:
            raise ValueError("Withdrawal value is greater than available balance")
        if withdrawal < 0:
            raise ValueError("Withdrawal value is negative")
        self.balance = self.balance - withdrawal


    @property
    def capacity(self):
        return self._capacity


    @capacity.setter
    def capacity(self, capacity):
        if capacity < 0:
            raise ValueError("Negative capacity")
        if type(capacity) != int and capacity != float("inf"):
            raise ValueError("Capacity is not an integer")
        self._capacity = capacity


    @property
    def balance(self):
        return self._balance


    @balance.setter
    def balance(self, balance):
        if balance < 0:
            raise ValueError("Negative balance")
        if balance > self.capacity:
            raise ValueError("Balance is greater than capacity")
        if type(balance) != float and type(balance) != int:
            raise ValueError("Balance is not a number")
        self._balance = balance


def main():
    intitial_balance, User_level, username, date = login_menu(user_data)
    date = datetime.date.strptime(date, "%Y-%m-%d")
    User_capacity = LEVELS[User_level]
    cash = Account(User_capacity)
    cash.deposit(intitial_balance)
    if interest(intitial_balance, User_level, date, INTEREST) != False:
        interest_gained, balance_with_interest = interest(intitial_balance, User_level, date, INTEREST)
        if balance_with_interest > cash.capacity:
            cash.balance = cash.capacity
            interest_gained = cash.capacity - intitial_balance
        else:
            cash.balance = balance_with_interest
        print(cash)
        print(f"Interest Earned: ${interest_gained:,.2f}")
    else:
        print(cash)
    while True:
        choice = selection_menu()
        execute_choice(choice, cash, username, user_data)


def login_menu(user_data: str):
    while True:
        print("""
    ======Platinum Financial Group======
    1. Login
    2. Create New Account
    3. Exit
    ====================================
        """)
        choice = input("Please select an option(1-3): ")
        try:
            if 1 <= int(choice) <= 3:
                choice = int(choice)
            else:
                raise ValueError
        except ValueError:
            print("""
            Please choose a valid option""")
            continue
        if choice == 1:
            initial_balance_and_level_and_username = login(user_data)
            if initial_balance_and_level_and_username == False:
                print("Please create an account or try logging in again.")
                continue
            else:
                return initial_balance_and_level_and_username
        
        if choice == 2:
            initial_balance_and_level_and_username = sign_up(user_data)
            if initial_balance_and_level_and_username == False:
                continue
            else:
                print("Account was succesfully created.")
                return initial_balance_and_level_and_username
        if choice == 3:
            sys.exit("Thank you for banking with Platinum Financial Group.")


def login(user_data: str):
    for i in range(3):
        username = input("Username: ")
        with open(user_data, "r") as file:
            file = csv.DictReader(file)
            for line in file:
                if username == line["Username"]:
                    key = line["Password"]
                    for i in range(3):
                        if i < 2:
                           print(f"You have {3 - int(i)} chances left")
                        else:
                           print(f"You have {3 - int(i)} chance left")
                        password = pwinput.pwinput(prompt="Password: ", mask="•")
                        if password == key:
                            return float(line["Balance"]), line["Account Level"], line["Username"], line["Date"]
                    return False
            if i < 2:
                print("Invalid username. Please try again.")
                continue
    return False


def sign_up(user_data: str):
    print("Thank you for choosing to open an account with Platinum Financial Group")
    while True:
        yes_or_no = input("Please confirm your interest in opening an account(yes or no) ")
        if yes_or_no.lower() == "yes":
            while True:
                selected_username = input("Username: ")
                with open(user_data, "r") as file:
                    file = csv.DictReader(file)
                    for line in file:
                        if selected_username == line["Username"]:
                            print("Username is already in use. Please Select a different one.")
                            break
                    else:
                        selected_password = pwinput.pwinput(prompt="Password: ", mask="•")
                        with open(user_data, "a", newline="") as file:
                            writer = csv.DictWriter(file, fieldnames=["Username", "Password", "Balance", "Account Level", "Date"])
                            writer.writerow({"Username": selected_username, "Password": selected_password, "Balance": 0, "Account Level": "Bronze", "Date": DATE})
                            return 0,"Bronze",selected_username,str(DATE)
        elif yes_or_no.lower() == "no":
            return False
        else:
            print("Please choose a valid option.")


def interest(balance: float, level: str, date: datetime.date, interest: dict):
    year = int(date.year)
    month = int(date.month)
    day = int(date.day)
    time = DATE - datetime.date(year,month,day)
    time = time.days
    if time == 0:
        return False
    else:
        balance_with_interest =((interest[level]) ** time) * balance
        interest = balance_with_interest - balance
        return interest, balance_with_interest


def selection_menu():
    while True:
        print("""
    =============Bank Menu==============
    1. Account Balance           
    2. Deposit Money             
    3. Withdraw Money            
    4. Upgrade your Bank Account
    5. View Account Level
    6. Exit                      
    ====================================
    """)
        choice = input("Please select an option(1-6): ")
        try:
            if 1 <= int(choice) <= 6:
                return int(choice)
            else:
                raise ValueError
        except ValueError:
            print("""
            Please choose a valid option""")
            continue


def execute_choice(choice: int, cash: Account, username: str, user_data: str):
    if choice == 1:
        print(cash)
    if choice == 2:
        execute_choice_2(cash)
    if choice == 3:
        execute_choice_3(cash)
    if choice == 4:
        execute_choice_4(cash)
    if choice == 5:
        level = list(LEVELS.keys())[list(LEVELS.values()).index(cash.capacity)]
        interest_rate = (INTEREST[level] - 1) * 100
        if cash.capacity == float("inf"):
            print(f"{level}: Unlimited max, {interest_rate:.2f}% Interest")
        else:
            print(f"{level}: ${cash.capacity} max, {interest_rate:.2f}% Interest")
    if choice == 6:
        execute_choice_6(cash, username, user_data)


def execute_choice_2(cash: Account):
    try:
        deposit_amount = float(input("How much money would you like to deposit? "))
        cash.deposit(deposit_amount)
        print(f"${deposit_amount:,.2f} succesfully deposited")
    except ValueError:
        print("Invalid deposit amount")


def execute_choice_3(cash: Account):
    try:
        withdrawal_amount = float(input("How much money would you like to withdraw? "))
        cash.withdraw(withdrawal_amount)
        print(f"${withdrawal_amount:,.2f} succesfully withdrawn")
    except ValueError:
        print("Invalid withdrawal amount")


def execute_choice_4(cash: Account):
    current_level = list(LEVELS.keys())[list(LEVELS.values()).index(cash.capacity)]
    while True:
        if cash.capacity == float("inf"):
            print("You are already at the maximum level")
            break
        else:
            print(f"""
        ===========Account Levels===========
        Your current level is {current_level}
        Bronze: $100 max, 0.1% Interest
        Silver: $1,000 max, 0.5% Interest
        Gold: $100,000 max 1% Interest
        Diamond: $1,000,000 max, 2% Interest
        Platinum: Unlimited max, 5% Interest
        Input 1 to cancel
        All interest is compounded daily
        ====================================
    """)
            answer = input("What level would you like to upgrade to? ")
            if answer.capitalize() in LEVELS.keys():
                answer = answer.capitalize()
                if LEVELS[answer] > cash.capacity:
                    if answer == "Silver":
                        print("Upgrading to Silver costs $10")
                        yes_or_no = input("Please confirm your choice to upgrade(yes or no). ")
                        if yes_or_no.lower() == "yes":
                            if cash.balance >= 10:
                                cash.withdraw(10)
                                cash.capacity = LEVELS[answer]
                                print("You have successfully upgraded to Silver.")
                                break
                            else:
                                print("Insufficient funds to upgrade to Silver.")
                                break
                    elif answer == "Gold":
                        print("Upgrading to Gold costs $100")
                        yes_or_no = input("Please confirm your choice to upgrade(yes or no). ")
                        if yes_or_no.lower() == "yes":
                            if cash.balance >= 100:
                                cash.withdraw(100)
                                cash.capacity = LEVELS[answer]
                                print("You have successfully upgraded to Gold.")
                                break
                            else:
                                print("Insufficient funds to upgrade to Gold")
                                break
                    elif answer == "Diamond":
                        print("Upgrading to Diamond costs $1,000")
                        yes_or_no == input("Please confirm your choice to upgrade(yes or no). ")
                        if yes_or_no.lower() == "yes":
                            if cash.balance >= 1000:
                                cash.withdraw(1000)
                                cash.capacity = LEVELS[answer]
                                print("You have successfully upgraded to Diamond.")
                                break
                            else:
                                print("Insufficient funds to upgrade to Diamond")
                                break
                    elif answer == "Platinum":
                        print("Upgrading to Platinum costs $100,000")
                        yes_or_no = input("Please confirm your choice to upgrade(yes or no). ")
                        if yes_or_no.lower() == "yes":
                            if cash.balance >= 100000:
                                cash.withdraw(100000)
                                cash.capacity = LEVELS[answer]
                                print("You have successfully upgraded to Platinum.")
                                break
                            else:
                                print("Insufficient funds to upgrade to Platinum")
                                break
                elif LEVELS[answer] < cash.capacity:
                    print("You cannot downgrade. No changes were made")
                    break
                else:
                    print("You are already at this level. No changes were made.")
                    break
            elif answer == "1":
                print("No changes made")
                break
            else:
                print("Please choose a valid option")


def execute_choice_6(cash: Account, username: str, user_data: str):
    level = list(LEVELS.keys())[list(LEVELS.values()).index(cash.capacity)]
    balance = f"{cash.balance:.2f}"
    with open(user_data, "r") as file:
        file = csv.DictReader(file, fieldnames=["Username", "Password", "Balance", "Account Level", "Date"])
        with open("temp_" + user_data, "w", newline="") as temp_file:
            writer = csv.DictWriter(temp_file, fieldnames=["Username", "Password", "Balance", "Account Level", "Date"])
            for line in file:
                    if line["Username"] == username:
                        writer.writerow({"Username": line["Username"], "Password": line["Password"], "Balance": balance, "Account Level": level, "Date": DATE})
                    else:
                        writer.writerow({"Username": line["Username"], "Password": line["Password"], "Balance": line["Balance"], "Account Level": line["Account Level"], "Date": line["Date"]})
    with open("temp_" + user_data, "r") as read_temp_file:
        read_temp_file = csv.DictReader(read_temp_file, fieldnames=["Username", "Password", "Balance", "Account Level", "Date"])
        with open(user_data, "w", newline="") as write_file:
            write_file = csv.DictWriter(write_file, fieldnames=["Username", "Password", "Balance", "Account Level", "Date"])
            for lines_to_copy in read_temp_file:
                write_file.writerow({"Username": lines_to_copy["Username"], "Password": lines_to_copy["Password"], "Balance": lines_to_copy["Balance"], "Account Level": lines_to_copy["Account Level"], "Date": lines_to_copy["Date"]})
    os.remove("temp_" + user_data)
    sys.exit("Thank you for banking with Platinum Financial Group.")


if __name__ == "__main__":
    main()