#!/usr/bin/env python3
"""
Birthday Countdown Timer
Counts down to a user's birthday with days, hours, minutes, and seconds.
"""

from datetime import datetime, timedelta
import sys


def get_valid_date():
    """
    Prompt user for month and day, validate the date, and return a datetime object.
    Handles invalid dates and prompts for re-entry.
    """
    while True:
        try:
            month = int(input("Enter your birth month (1-12): "))
            day = int(input("Enter your birth day (1-31): "))
            
            # Validate month range
            if month < 1 or month > 12:
                print("Invalid month! Please enter a value between 1 and 12.\n")
                continue
            
            # Validate day range
            if day < 1 or day > 31:
                print("Invalid day! Please enter a value between 1 and 31.\n")
                continue
            
            # Get current year to test if the date is valid
            current_year = datetime.now().year
            
            # Try to create a datetime object to validate the date exists
            # (e.g., February 30th doesn't exist)
            test_date = datetime(current_year, month, day)
            
            return month, day
            
        except ValueError as e:
            print(f"Invalid date! That date doesn't exist (e.g., February 30th).\n")
        except KeyboardInterrupt:
            print("\n\nExiting...")
            sys.exit(0)
        except Exception as e:
            print(f"Invalid input! Please enter numeric values.\n")


def calculate_countdown(name, month, day):
    """
    Calculate the countdown to the birthday and display it.
    If today is the birthday, display a birthday message.
    """
    # Get current date and time
    now = datetime.now()
    
    # Create target date for this year
    target = datetime(now.year, month, day, 0, 0, 0)
    
    # If today is after the target date, move to next year
    if now > target:
        target = datetime(now.year + 1, month, day, 0, 0, 0)
    
    # Calculate the time difference
    time_diff = target - now
    
    # Check if today is the birthday (same month and day)
    if now.month == month and now.day == day:
        print(f"\n🎉 Happy Birthday, {name}! 🎉\n")
        return
    
    # Convert time difference to days, hours, minutes, seconds
    total_seconds = int(time_diff.total_seconds())
    
    days = total_seconds // 86400  # 86400 seconds in a day
    remaining_seconds = total_seconds % 86400
    
    hours = remaining_seconds // 3600  # 3600 seconds in an hour
    remaining_seconds %= 3600
    
    minutes = remaining_seconds // 60
    seconds = remaining_seconds % 60
    
    # Display the countdown
    print(f"\n⏰ Countdown to {name}'s Birthday ⏰")
    print(f"[{days:03d}] days, [{hours:02d}] hours, [{minutes:02d}] minutes, [{seconds:02d}] seconds.\n")


def main():
    """
    Main function to run the Birthday Countdown Timer.
    """
    print("=" * 50)
    print("        🎂 Birthday Countdown Timer 🎂")
    print("=" * 50)
    print()
    
    # Get user's name
    try:
        name = input("What is your name? ").strip()
        if not name:
            name = "Friend"
        print()
    except KeyboardInterrupt:
        print("\n\nExiting...")
        sys.exit(0)
    
    # Get valid birth date
    month, day = get_valid_date()
    
    # Calculate and display countdown
    calculate_countdown(name, month, day)


if __name__ == "__main__":
    main()

