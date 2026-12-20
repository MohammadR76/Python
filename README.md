# Python Scripts Collection

A comprehensive collection of Python scripts demonstrating various programming concepts including data analysis, command-line interfaces, password generation, modular programming, and contact management.

## Table of Contents

1. [Scripts Collection](#scripts-collection)
2. [Address Book Application](#address-book-application)

---

## Scripts Collection

### 1. `data.py`
Contains team data for the football league analysis.

**Data Structure:**
- Teams list with names and match results
- Result symbols: `w` (win), `d` (draw), `l` (loss)

### 2. `Code.py`
Main script for analyzing football league results and calculating team scores.

**Features:**
- Parse match results
- Calculate scores (3 points per win, 1 point per draw)
- Filter teams by passing grade (score ≥ 50)
- Sort teams by score

**Usage:**
```bash
python Code.py
```

**Output:** Ranked list of teams by score

---

### 3. `Sys.py`
Basic random password generator using command-line arguments with `sys.argv`.

**Features:**
- Generate passwords of specified length
- Uses `sys.argv` for command-line input

**Usage:**
```bash
python Sys.py <length>
```

**Parameters:**
- `<length>` - Password length (integer)

**Example:**
```bash
python Sys.py 12
# Output: Random 12-character password
```

---

### 4. `argparse.py`
Demonstrates basic usage of the `argparse` module for command-line argument parsing.

**Features:**
- Define optional positional arguments
- Set default values
- Parse command-line arguments

**Usage:**
```bash
python argparse.py [my_arg]
```

**Parameters:**
- `my_arg` - Optional positional argument (default: 'default_value')

**Example:**
```bash
python argparse.py hello
# Output: The value of my_arg is: hello

python argparse.py
# Output: The value of my_arg is: default_value
```

---

### 5. `main.py`
Advanced password generator with comprehensive command-line options using `argparse`.

**Features:**
- Generate passwords with custom character sets
- Support for uppercase, lowercase, digits, and punctuation
- Full argument parsing with help messages
- Flexible options via CLI flags

**Usage:**
```bash
python main.py <length> [OPTIONS]
```

**Parameters:**
- `<length>` - Password length (integer, required)
- `-u, --upper` - Include uppercase letters
- `-l, --lower` - Include lowercase letters
- `-d, --digit` - Include digits
- `-p, --pun` - Include punctuation

**Examples:**
```bash
# Basic usage (letters only)
python main.py 16

# With uppercase and digits
python main.py 20 -u -d

# With all character types
python main.py 32 -u -l -d -p

# Full options
python main.py 24 --upper --lower --digit --pun
```

**Function:**

| Function | Parameters | Returns | Description |
|----------|-----------|---------|-------------|
| `create_password()` | length, upper, lower, digit, pun | str | Generates random password with specified options |

---

### 6. `echo.py`
Simple module demonstrating basic function definition and execution.

**Features:**
- Simple echo function
- Module can be imported or run directly

**Usage:**
```bash
python echo.py
# Output: Hi from Echo
```

**Import as Module:**
```python
from echo import echo
echo()  # Output: Hi from Echo
```

---

## Address Book Application

![Python 3.6+](https://img.shields.io/badge/Python-3.6%2B-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-standard%20library%20only-2E7D32)

A terminal-based contact management application for adding, viewing, updating, and deleting contacts. All data is stored locally in CSV format.

### Features

- **Add Contacts** - Store name, phone number, email, and address
- **View Contacts** - Display all saved contacts with full details
- **Update Contacts** - Modify contact information by phone number
- **Delete Contacts** - Remove contacts by phone number
- **Persistent Storage** - Automatic CSV file saving and loading
- **No Dependencies** - Uses Python standard library only

### Quick Start

```bash
python3 Project_Python.py
```

On Windows:
```bash
py Project_Python.py
```

**First Run:** The app will create `address_book.txt` automatically when you save your first contact.

### Menu Options

| Option | Action | Details |
|--------|--------|---------|
| `1` | Add | Enter name, phone (digits only), email, and address |
| `2` | View | Display all contacts with full details |
| `3` | Update | Find by phone number and modify fields |
| `4` | Delete | Remove a contact by phone number |
| `5` | Exit | Close the app (changes auto-saved) |

### Usage Example

```text
Enter your choice (1/2/3/4/5): 1
Add new contacts:
Name: Alex Morgan
Phone: 2025550142
Email: alex@example.com
Address: 42 Maple Street
Alex Morgan has been added to your address book

Enter your choice (1/2/3/4/5): 2
Your Address Book:
Name : Alex Morgan
Phone : 2025550142
Email : alex@example.com
Address : 42 Maple Street
------------------------------
```

### Editing Contacts

- **Press Enter to skip** fields you want to keep unchanged
- **Phone numbers cannot be edited** - delete and re-add to change
- **Multiple fields:** Only the first non-empty value is applied (order: name → email → address)
- **Duplicate phone numbers** allowed - operations affect first match

### Project Files

| File | Purpose |
|------|---------|
| `Project_Python.py` | Main address book application |
| `arg.py` | Example of `sys.argv` usage (standalone demo) |
| `address_book.txt` | Generated CSV file with contacts (auto-created) |

### Data Security

Contacts are stored as plain text CSV. **Keep personal data private:**

Add to `.gitignore` before committing:
```gitignore
address_book.txt
```

### Storage Format

The app creates `address_book.txt` with this structure:
```
Name,Phone,Email,Address
Alex Morgan,2025550142,alex@example.com,42 Maple Street
```

### Requirements

- Python 3.6+
- Standard library only (no external packages needed)

---

## Rock, Paper, Scissors Game

A fun interactive game where you play Rock, Paper, Scissors against the computer. First to 3 wins takes the match!

### Features

- **Interactive Gameplay** - Play against the computer with real-time feedback
- **Input Validation** - Recursive validation for user choices
- **Scoreboard Tracking** - Live score updates and final results
- **Replay Option** - Play multiple matches without restarting
- **Config-Based Design** - Game rules and choices stored separately

### Files

| File | Purpose |
|------|---------|
| `main-(2).py` | Main game logic and gameplay handler |
| `config.py` | Game configuration, rules, and scoreboard |

### Quick Start

```bash
python main-(2).py
```

### How to Play

1. Run the game
2. Enter your choice: **r** (Rock), **p** (Paper), or **s** (Scissors)
3. Computer makes its choice
4. First to 3 wins takes the match
5. Choose to play again or exit

### Game Rules

| Matchup | Winner |
|---------|--------|
| Paper vs Rock | Paper |
| Paper vs Scissors | Scissors |
| Rock vs Scissors | Rock |
| Same choice | Draw |

### Example Gameplay

```text
Enter your choice please (r, p, s): r
user: r     system: s     result: You win
Enter your choice please (r, p, s): p
user: p     system: r     result: You win
Enter your choice please (r, p, s): s
user: s     system: p     result: You win
##############################
##  user: 3                   ##
##  system: 0                 ##
##  last game: You win        ##
##############################
Do you want to play again? (y/n)
```

### Game Functions

| Function | Parameters | Returns | Description |
|----------|-----------|---------|-------------|
| `get_user_choice()` | - | str | Gets and validates player input (recursive) |
| `get_system_choice()` | - | str | Returns random computer choice |
| `find_winner()` | user, system | str/None | Determines winner based on game rules |
| `update_scoreboard()` | result | None | Updates and displays scoreboard |
| `play()` | - | None | Main game loop handler |

### Configuration (`config.py`)

```python
GAME_CHOICES = ("r", "p", "s")  # Rock, Paper, Scissors
RULES = {
    ('p', 'r'): 'p',
    ('p', 's'): 's',
    ('r', 's'): 'r',
}
scoreboard = {
    'user': 0,
    'system': 0
}
```

---

## Learning Concepts

✅ **Data Processing:** Using `map()`, `filter()`, and lambda functions  
✅ **Command-Line Interfaces:** Working with `sys.argv` and `argparse` modules  
✅ **String Manipulation:** Python's `string` module and character handling  
✅ **Random Generation:** Creating random choices with `random.choices()`  
✅ **Functional Programming:** Applying functional programming patterns  
✅ **Modular Programming:** Creating reusable functions and modules  
✅ **CLI Best Practices:** Proper argument parsing and help documentation  
✅ **File I/O:** Reading and writing CSV files for data persistence  
✅ **Data Management:** CRUD operations (Create, Read, Update, Delete)  

## Requirements

- Python 3.6+
- Standard library modules: `sys`, `argparse`, `string`, `random`, `csv`

## Version

v1.0

---

**Note:** This collection contains educational examples demonstrating various Python concepts, CLI development, file I/O operations, and best practices for command-line and data management applications.
