import random

# Global variables to store lottery settings
total_numbers = 0
picked_numbers = 0
ticket_price = 0
prize_tiers = []
user_tickets = []

def setup_lottery():
    """Set up the rules of the lottery"""
    global total_numbers, picked_numbers, ticket_price, prize_tiers
    
    print("Setting up lottery rules...")
    
    # Get basic lottery settings
    total_numbers = int(input("How many total numbers are in the lottery? "))
    picked_numbers = int(input("How many numbers are picked each time? "))
    ticket_price = float(input("What is the price of one ticket? "))
    
    # Get prize information
    num_tiers = int(input("How many prize tiers? "))
    prize_tiers = []
    
    # Start from the highest tier (most numbers correct)
    for i in range(num_tiers):
        correct_numbers = picked_numbers - i  # 7, 6, 5, 4 if picked_numbers=7
        prize_money = float(input(f"Prize for {correct_numbers} correct numbers: "))
        prize_tiers.append({"correct": correct_numbers, "prize": prize_money})
    
    print("Lottery rules set up!")
    print(f"Numbers 1-{total_numbers}, pick {picked_numbers}, ticket costs {ticket_price}")

def buy_tickets():
    """Let user buy lottery tickets"""
    global user_tickets
    
    num_tickets = int(input("How many tickets do you want to buy? "))
    user_tickets = []
    
    for ticket_num in range(num_tickets):
        print(f"\nTicket {ticket_num + 1}:")
        choice = input("Do you want to (1) pick numbers yourself or (2) use random numbers? ")
        
        if choice == "1":
            # User picks their own numbers
            ticket = []
            print(f"Pick {picked_numbers} different numbers from 1 to {total_numbers}")
            
            for i in range(picked_numbers):
                while True:
                    number = int(input(f"Enter number {i + 1}: "))
                    
                    # Check if number is valid and not already picked
                    if number < 1 or number > total_numbers:
                        print(f"Number must be between 1 and {total_numbers}")
                    elif number in ticket:
                        print("You already picked that number!")
                    else:
                        ticket.append(number)
                        break
        else:
            # Generate random numbers
            ticket = []
            while len(ticket) < picked_numbers:
                number = random.randint(1, total_numbers)
                if number not in ticket:  # Make sure no duplicates
                    ticket.append(number)
            
            ticket.sort()  # Sort for easier reading
            print(f"Your random numbers: {ticket}")
        
        user_tickets.append(ticket)
    
    print(f"\nYou bought {num_tickets} tickets for a total of {num_tickets * ticket_price} money")

def run_single_lottery():
    """Run the lottery once and check results"""
    if not user_tickets:
        print("You need to buy tickets first!")
        return
    
    # Generate winning numbers
    winning_numbers = []
    while len(winning_numbers) < picked_numbers:
        number = random.randint(1, total_numbers)
        if number not in winning_numbers:
            winning_numbers.append(number)
    
    winning_numbers.sort()
    print(f"\nWinning numbers: {winning_numbers}")
    
    total_winnings = 0
    
    # Check each ticket
    for i, ticket in enumerate(user_tickets):
        print(f"\nTicket {i + 1}: {ticket}")
        
        # Count how many numbers match
        correct_count = 0
        for number in ticket:
            if number in winning_numbers:
                correct_count += 1
        
        print(f"You got {correct_count} numbers correct!")
        
        # Check if they won a prize
        prize_won = 0
        for tier in prize_tiers:
            if correct_count == tier["correct"]:
                prize_won = tier["prize"]
                break
        
        if prize_won > 0:
            print(f"You won {prize_won} money!")
            total_winnings += prize_won
        else:
            print("No prize this time.")
    
    # Show final results
    money_spent = len(user_tickets) * ticket_price
    net_result = total_winnings - money_spent
    
    print("\n--- RESULTS ---")
    print(f"Money spent on tickets: {money_spent}")
    print(f"Total winnings: {total_winnings}")
    print(f"Net result: {net_result}")
    
    if net_result > 0:
        print("You made money!")
    elif net_result == 0:
        print("You broke even!")
    else:
        print("You lost money!")

def simulate_multiple_weeks():
    """Simulate lottery for multiple weeks"""
    if not user_tickets:
        print("You need to buy tickets first!")
        return
    
    weeks = int(input("How many weeks do you want to simulate? "))
    
    total_spent = 0
    total_won = 0
    
    print(f"\nSimulating {weeks} weeks...")
    
    for week in range(1, weeks + 1):
        # Generate winning numbers for this week
        winning_numbers = []
        while len(winning_numbers) < picked_numbers:
            number = random.randint(1, total_numbers)
            if number not in winning_numbers:
                winning_numbers.append(number)
        
        # Check all tickets for this week
        week_winnings = 0
        for ticket in user_tickets:
            correct_count = 0
            for number in ticket:
                if number in winning_numbers:
                    correct_count += 1
            
            # Check for prizes
            for tier in prize_tiers:
                if correct_count == tier["correct"]:
                    week_winnings += tier["prize"]
                    break
        
        # Calculate costs and results for this week
        week_spent = len(user_tickets) * ticket_price
        week_net = week_winnings - week_spent
        
        total_spent += week_spent
        total_won += week_winnings
        
        print(f"Week {week}: Spent {week_spent}, Won {week_winnings}, Net: {week_net}")
    
    # Final summary
    final_net = total_won - total_spent
    print("\n--- FINAL SUMMARY ---")
    print(f"Total weeks: {weeks}")
    print(f"Total spent: {total_spent}")
    print(f"Total won: {total_won}")
    print(f"Final net result: {final_net}")
    
    if final_net > 0:
        print("You made money overall!")
    else:
        print(f"You lost {abs(final_net)} money overall!")

def main():
    """Main program loop"""
    print("Welcome to the Lottery Simulator!")
    
    while True:
        print("\n--- MENU ---")
        print("1. Set up lottery rules")
        print("2. Buy lottery tickets")
        print("3. Run lottery once")
        print("4. Simulate multiple weeks")
        print("5. Exit")
        
        choice = input("What would you like to do? ")
        
        if choice == "1":
            setup_lottery()
        elif choice == "2":
            if total_numbers == 0:
                print("Please set up lottery rules first!")
            else:
                buy_tickets()
        elif choice == "3":
            run_single_lottery()
        elif choice == "4":
            simulate_multiple_weeks()
        elif choice == "5":
            print("Thanks for playing!")
            break
        else:
            print("Please choose 1, 2, 3, 4, or 5")

# Start the program
if __name__ == "__main__":
    main()
