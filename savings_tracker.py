import datetime

# 1. Requirements Gathering (Variables)
user_id = "User_123"
target_amount = 1000.00
target_date = datetime.date(2026, 5, 1) # Set for May 1st, 2026
current_savings = 0.0

# 2. Functional Definition: Update Savings
def update_savings(deposit):
    global current_savings
    current_savings += deposit
    print(f"Update: ${deposit} added. Current balance: ${current_savings}")

# 3. Logic: Check Status & Notification
def check_goal_status():
    today = datetime.date.today()
    days_remaining = (target_date - today).days
    
    if current_savings >= target_amount:
        print("Status: Goal Achieved! 🥳")
    elif days_remaining <= 7:
        # Notification Logic
        shortfall = target_amount - current_savings
        print(f"NOTIFICATION: Alert! Your goal is due in {days_remaining} days.")
        print(f"You still need to save ${shortfall} to reach your target.")
    else:
        print(f"Keep going! You have {days_remaining} days left.")

# --- Simulation ---
update_savings(200) # User saves $200
check_goal_status()   # System checks if they are on track