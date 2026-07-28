# Python Basic Projects

## Week 2 Problems

### 1. Functions and Modules

---

### 2. Currency Converter with Modules

**Problem:**

Create a function `convert_currency(amount, currency_type)` that converts US Dollars to either:

- EUR (multiply by **0.92**)
- INR (multiply by **83.50**)

Return the converted amount.

#### Example 1

**Input**
```python
convert_currency(100, "INR")
```

**Output**
```python
8350.0
```

#### Example 2

**Input**
```python
convert_currency(50, "EUR")
```

**Output**
```python
46.0
```

---

### 3. Dynamic Password Generator

**Problem:**

Write a function `generate_password(length)` that takes a password length, uses the built-in `random` module to generate a password using letters and numbers, and returns the generated password.

#### Example 1

**Input**
```python
generate_password(6)
```

**Output**
```python
"a7K9p2"
```

#### Example 2

**Input**
```python
generate_password(8)
```

**Output**
```python
"xR4v1WqL"
```

---

### 4. Random Dice Roller Game

**Problem:**

Write a function `roll_dice(sides)` that simulates rolling a die with the specified number of sides.

#### Example 1

**Input**
```python
roll_dice(6)
```

**Output**
```python
4
```

#### Example 2

**Input**
```python
roll_dice(20)
```

**Output**
```python
17
```

---

### 5. Tuple Extractor and Swapper

**Problem:**

Write a function `swap_extremes(data_tuple)` that swaps the first and last elements of a tuple and returns the new tuple.

#### Example 1

**Input**
```python
swap_extremes((1, 2, 3, 4))
```

**Output**
```python
(4, 2, 3, 1)
```

#### Example 2

**Input**
```python
swap_extremes((10, 20, 30))
```

**Output**
```python
(30, 20, 10)
```

---

### 6. Custom Countdown Timer Module

**Problem:**

Import the built-in `time` module and write a function `countdown(seconds)` that counts down from the given number and prints **"Time's up!"**

#### Example 1

**Input**
```python
countdown(3)
```

**Output**
```text
3
2
1
Time's up!
```

#### Example 2

**Input**
```python
countdown(2)
```

**Output**
```text
2
1
Time's up!
```

---

# Conditional Statements with Functions and Return Statements

---

### 1. ATM Cash Withdrawal Simulator

**Problem:**

Write a function `atm_withdraw(balance, amount)` that:

- Checks whether the amount is a multiple of 10.
- Checks whether the balance is sufficient.
- Returns the updated balance after withdrawal.

#### Example 1

**Input**
```python
atm_withdraw(500, 200)
```

**Output**
```text
200 dispensed, New Balance: 300
```

#### Example 2

**Input**
```python
atm_withdraw(500, 55)
```

**Output**
```text
Invalid amount
```

---

### 2. Traffic Light Fine Calculator

**Problem:**

Create a function `check_traffic_fine(color, speed)`.

Rules:

- Red + speed > 0 → Fine issued
- Yellow + speed > 20 → Warning issued
- Otherwise → No fine

#### Example 1

**Input**
```python
check_traffic_fine("Red", 10)
```

**Output**
```text
Fine issued
```

#### Example 2

**Input**
```python
check_traffic_fine("Green", 50)
```

**Output**
```text
No fine
```

---

### 3. Movie Ticket Pricing Engine

**Problem:**

Write a function `calculate_ticket(age, showtime_hour)`.

Rules:

- Normal price = 12
- Children (<12): 50% discount
- Seniors (>65): 30% discount
- Matinee (<16): ₹2 off final price

#### Example 1

**Input**
```python
calculate_ticket(10, 14)
```

**Output**
```python
4.0
```

#### Example 2

**Input**
```python
calculate_ticket(70, 18)
```

**Output**
```python
8.4
```

---

### 4. Leap Year Checker

**Problem:**

Write a function `is_leap_year(year)` that returns `True` if the year is a leap year; otherwise, return `False`.

#### Example 1

**Input**
```python
is_leap_year(2024)
```

**Output**
```python
True
```

#### Example 2

**Input**
```python
is_leap_year(2023)
```

**Output**
```python
False
```

---

### 5. E-Commerce Shipping Cost Estimator

**Problem:**

Write a function `calculate_shipping(total, destination)`.

Rules:

- Domestic: Free if total > 50, otherwise 5
- International: 15, but only 5 if total > 150

#### Example 1

**Input**
```python
calculate_shipping(60, "Domestic")
```

**Output**
```python
0
```

#### Example 2

**Input**
```python
calculate_shipping(200, "International")
```

**Output**
```python
5
```

---

### 6. Password Strength Validator

**Problem:**

Write a function `validate_password(pwd)`.

Conditions:

- Minimum length: 8
- Contains a number
- Contains one special character (`!`, `@`, `#`)

Return:

- Strong
- Moderate
- Weak

#### Example 1

**Input**
```python
validate_password("Password123!")
```

**Output**
```text
Strong
```

#### Example 2

**Input**
```python
validate_password("pass1")
```

**Output**
```text
Weak
```
