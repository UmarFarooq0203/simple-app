print("Muhammad Umar Farooq - PIAIC255724")


acc_no = 1234
ATM_Simulator = {acc_no: {"name": "Umar", "pin": 1122, "balance": 50.8}}
choice = 0


def view_balance():
  print(f"Your balance is {ATM_Simulator[account_number]['balance']}")

def deposit_money():
  deposit_amount = float(input("Enter the amount you want to deposit: "))
  ATM_Simulator[account_number]['balance'] += deposit_amount
  print(f"You have deposited {deposit_amount}. Your new balance is {ATM_Simulator[account_number]['balance']}")

def withdraw_money():
  withdraw_amount = float(input("Enter the amount you want to withdraw: "))
  if withdraw_amount <= ATM_Simulator[account_number]['balance']:
    ATM_Simulator[account_number]['balance'] -= withdraw_amount
    print(f"You have withdrawn {withdraw_amount}. Your new balance is {ATM_Simulator[account_number]['balance']}")
  else:
    print(f"Insufficient funds. Your balance is {ATM_Simulator[account_number]['balance']}")

print("Welcome to Python ATM")
account_number = int(input("Enter your account number: "))
if account_number not in ATM_Simulator:
  print("Invalid account number. Please try again.")
  exit()
else:
  pin = int(input("Enter your pin: "))
  if pin != ATM_Simulator[account_number]['pin']:
    print("Invalid pin. Please try again.")
    exit()
  else:
    print("Login is Successful")
    print(f'''Welcome {ATM_Simulator[account_number]["name"]}, Please select an option:
1. View Balance
2. Deposit Money
3. WithdrW Money
4. Exit''')
    print("Enter your choice:")
    choice = int(input())
    while choice !=4:
      if choice == 1:
        view_balance()
      elif choice == 2:
        deposit_money()
      elif choice == 3:
        withdraw_money()
      else:
        print("Invalid choice. Please try again.")
      print("For another Service, Please enter your choice:")
      choice = int(input())