# Build-It-Yourself
Welcome to the challenge! We are giving you almost zero code (less than 8%). You and your team must read the mission briefs below and write the Python logic yourselves. You have 2 hours, a South African theme, and a strict "No-Merge" Git rule. Let’s see what you can build!

# 🇿🇦 The 2-Hour SA Mini-Games: "Build It Yourself" Edition 🇿🇦

Welcome to the challenge! We are giving you almost zero code (less than 8%). You and your team must read the mission briefs below and write the Python logic yourselves.

You have **2 hours**, a **South African theme**, and a strict **"No-Merge" Git rule**. Let’s see what you can build!

---

## ⏱️ The 2-Hour Game Plan

- **0:00 - 0:15:** Setup Git, create your isolated branches, and read your mission brief.
- **0:15 - 1:15:** Code your game! (Follow the step-by-step instructions below).
- **1:15 - 1:30:** Test your code locally, fix bugs, and push to GitHub.
- **1:30 - 2:00:** Facilitator switches branches to play both games. Show off your work!

---

## 🌳 The "No-Merge" Git Rules

To avoid merge conflicts, Team A and Team B will **never** touch the same file.

1. **Clone the repo:**
   `git clone <your-repo-url>`

2. **Team A:** 
   `git checkout -b team-a-branch`
   *(Only edit `team_a_game.py`)*

3. **Team B:** 
   `git checkout -b team-b-branch`
   *(Only edit `team_b_game.py`)*

4. **Push your work:**
   `git add .`
   `git commit -m "your commit message"`
   `git push origin <your-branch>`

---

## 👥 Team Roles (Inside your group of 3)

- 🚗 **The Driver:** The only person allowed to type code.
- 🗺️ **The Navigator:** Reads the mission brief, spots logic errors, and suggests fun SA slang for the print statements.
- 💾 **The Git Master:** Handles all terminal Git commands (`add`, `commit`, `push`) and checks the GitHub website.

---

## 🟢 TEAM A MISSION: "Eish, Stage 6!" (Loadshedding Survival)

### 📄 Your Starter File (`team_a_game.py`)

This is the **ONLY** code we are giving you. The rest is up to you!

```python
# team_a_game.py
# ==========================================
# 🇿🇦 TEAM A: "Eish, Stage 6!" Starter Code
# ==========================================

print("🔌 Welcome to 'Eish, Stage 6!' - The Loadshedding Survival Game!")
print("You have 4 hours of loadshedding ahead of you. Let's see if you survive.")

# TODO: Step 1 - Set up your variables below!
```

### 📋 Your Step-by-Step Instructions

**Step 1: Set the Scene (Variables & Data Types)**
- Create a variable for `player_name` (String).
- Create a variable for `phone_battery` starting at `100` (Integer).
- Create a variable for `hours_passed` starting at `0` (Integer).
- Create a boolean variable called `is_surviving` set to `True`.

**Step 2: The Clock is Ticking (While Loop)**
- Write a `while` loop that keeps running as long as `hours_passed` is less than `4`.
- Inside the loop, print what hour it is.
- At the very bottom of the loop, add `1` to `hours_passed`.

**Step 3: Make Choices (If / Elif / Else)**
- Inside the `while` loop, use `input()` to ask the player what they want to do:
  1. Scroll TikTok
  2. Read a physical book
- Use `if`, `elif`, and `else` to handle their choice.

**Step 4: Consequences (Basic Operators & Booleans)**
- If they choose **TikTok**: subtract `25` from `phone_battery` using the `-=` operator.
- If they choose the **book**: print a nice message, battery stays the same.
- If they type **anything else**: print an error message.

**Step 5: Think Ahead (Nested Conditionals)**
- Inside the "TikTok" `if` block, add a nested `if` statement.
- Check if `phone_battery` is less than or equal to `20`.
- If it is, print a warning: `"🪫 Warning! Battery critical!"` and set `is_surviving = False`.

**Step 6: The Final Verdict (Comparison Operators)**
- **Outside** the `while` loop (when the 4 hours are up), write an `if/else` statement.
- Check if `phone_battery > 0` **AND** `is_surviving == True`.
- Print a success or game over message based on the result!

---
*Happy Coding! 🚀*



## 🔵 TEAM B MISSION: "Spaza Shop Hustle"

### 📄 Your Starter File (`team_b_game.py`)

This is the **ONLY** code we are giving you. The rest is up to you!

```python
# team_b_game.py
# ==========================================
# 🔵 TEAM B: "Spaza Shop Hustle" Starter Code
# ==========================================

print("🛒 Welcome to the 'Spaza Shop Hustle' - Time to make some money!")
print("The morning rush is about to begin. Let's see how much profit you can make.")

# TODO: Step 1 - Set up your variables below!
```

### 📋 Your Step-by-Step Instructions

**Step 1: Open the Till (Variables & Data Types)**
- Create a variable for `cash_in_till` starting at `50.00` (Float).
- Create a variable for `customers_served` starting at `0` (Integer).
- Create a list called `stock` containing three items: `["bread", "maputi", "coke"]`.

**Step 2: The Morning Rush (For Loop)**
- Write a `for` loop that runs exactly 5 times (use `range(1, 6)`).
- Inside the loop, print which customer number is walking in.

**Step 3: What Do They Want? (If / Elif / Else)**
- Inside the `for` loop, create a variable called `wanted_item`.
- Hardcode it for now: Just set `wanted_item = "bread"` for the first 3 customers, and `wanted_item = "sweets"` for the last 2.
- Use `input()` or just `print()` to show what the customer wants.
- Write an `if/elif/else` block to check if the item is in the `stock` list.

**Step 4: Make the Sale (Basic Operators & Booleans)**
- If the item is in stock:
  - Add `15.00` to `cash_in_till` using the `+=` operator.
  - Add `1` to `customers_served`.
  - Print a success message.
- If the item is not in stock:
  - Print an apology message (`"Sorry, we don't have that"`).

**Step 5: Manager Checks the Till (Nested Conditionals)**
- Inside the "item is in stock" `if` block, add a nested `if` statement.
- Check if `cash_in_till` is greater than `100.00`.
- If it is, print a special message: `"💰 We are making great profit today!"`

**Step 6: Closing Time (Comparison Operators)**
- **Outside** the `for` loop, write a final `if/elif/else` statement.
- Compare `cash_in_till` to see if it's `> 100`, `> 50`, or `<= 50`.
- Print a final message rating their day (Huge success / Not bad / Eish, we lost money).

---
*Happy Coding! 🚀*
