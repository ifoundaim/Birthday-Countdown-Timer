# 🎂 Birthday Countdown Timer

A simple Python script that counts down to your birthday with precision timing in days, hours, minutes, and seconds.

## Features

- ⏰ Real-time countdown to your birthday
- ✅ Input validation (no crashes from impossible dates!)
- 🎉 Special message when it's your birthday
- 📅 Automatically rolls over to next year if the date has passed
- 🚀 Clean, formatted output

## Requirements

- Python 3.x (no external dependencies required!)

## Usage

Run the script from your terminal:

```bash
python3 birthday_countdown.py
```

Or make it executable:

```bash
chmod +x birthday_countdown.py
./birthday_countdown.py
```

## How It Works

1. **Enter your name** - Personalize the countdown
2. **Enter your birth month** (1-12) - e.g., 5 for May
3. **Enter your birth day** (1-31) - e.g., 15
4. **See your countdown!** - Displayed in the format: `[DDD] days, [HH] hours, [MM] minutes, [SS] seconds`

## Examples

### Countdown Display
```
⏰ Countdown to John's Birthday ⏰
[045] days, [12] hours, [34] minutes, [56] seconds.
```

### Birthday Display
```
🎉 Happy Birthday, John! 🎉
```

### Error Handling
- Invalid month (e.g., 13): Prompts for re-entry
- Invalid day (e.g., 32): Prompts for re-entry
- Impossible date (e.g., February 30): Prompts for re-entry
- Non-numeric input: Prompts for re-entry
- Ctrl+C: Gracefully exits

## Technical Details

- Uses system clock for accurate time tracking
- Automatically adjusts for dates that have passed this year
- Detects if today is your birthday (checks month and day match)
- No external dependencies - uses only Python standard library

Enjoy counting down to your special day! 🎈

