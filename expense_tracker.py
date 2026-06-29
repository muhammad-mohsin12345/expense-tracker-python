import csv
import os
from datetime import datetime
from colorama import Fore, Style, init

init(autoreset=True)

FILE = "expenses.csv"

def init_file():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Category", "Amount", "Description"])

def add_expense():
    print(Fore.CYAN + "\n➕ Naya Kharch Add Karo")
    categories = ["Food", "Transport", "Shopping", "Bills", "Health", "Other"]
    
    print(Fore.YELLOW + "\nCategories:")
    for i, cat in enumerate(categories, 1):
        print(Fore.WHITE + f"  {i}. {cat}")
    
    choice = int(input(Fore.GREEN + "\nCategory number chuno: "))
    category = categories[choice - 1]
    amount = float(input(Fore.GREEN + "Amount (Rs): "))
    desc = input(Fore.GREEN + "Description: ")
    date = datetime.now().strftime("%Y-%m-%d")
    
    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, category, amount, desc])
    
    print(Fore.GREEN + "✅ Kharch save ho gaya!")

def view_expenses():
    print(Fore.CYAN + "\n📋 Sare Kharchay:")
    print(Fore.CYAN + "="*55)
    print(Fore.YELLOW + f"{'Date':<12} {'Category':<12} {'Amount':<10} {'Description'}")
    print(Fore.CYAN + "="*55)
    
    total = 0
    with open(FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(Fore.WHITE + f"{row['Date']:<12} {row['Category']:<12} Rs{row['Amount']:<9} {row['Description']}")
            total += float(row['Amount'])
    
    print(Fore.CYAN + "="*55)
    print(Fore.RED + f"💰 Total Kharch: Rs{total:.2f}")

def monthly_report():
    month = input(Fore.GREEN + "\nKaunsa month? (YYYY-MM): ")
    print(Fore.CYAN + f"\n📊 {month} ki Report:")
    print(Fore.CYAN + "="*40)
    
    totals = {}
    with open(FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['Date'].startswith(month):
                cat = row['Category']
                totals[cat] = totals.get(cat, 0) + float(row['Amount'])
    
    if totals:
        for cat, amt in totals.items():
            print(Fore.YELLOW + f"  {cat:<15} Rs{amt:.2f}")
        print(Fore.CYAN + "="*40)
        print(Fore.RED + f"  Total: Rs{sum(totals.values()):.2f}")
    else:
        print(Fore.RED + "❌ Is month ka koi kharch nahi mila!")

def main():
    init_file()
    while True:
        print(Fore.MAGENTA + "\n💰 Expense Tracker")
        print(Fore.WHITE + "1. Kharch Add Karo")
        print(Fore.WHITE + "2. Sare Kharchay Dekho")
        print(Fore.WHITE + "3. Monthly Report")
        print(Fore.WHITE + "4. Exit")
        
        choice = input(Fore.GREEN + "\nOption chuno (1-4): ")
        
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_report()
        elif choice == "4":
            print(Fore.YELLOW + "👋 Bye!")
            break
        else:
            print(Fore.RED + "❌ Galat option!")

main()