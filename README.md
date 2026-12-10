<div align="center">

# 🧮 Python CLI Calculator

**A clean, colourful and crash-resistant calculator for your terminal**

![Python](https://img.shields.io/badge/Python-3.6%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-None-2EA44F?style=for-the-badge)
![Interface](https://img.shields.io/badge/Interface-CLI-4D4D4D?style=for-the-badge&logo=windowsterminal&logoColor=white)
![Internship](https://img.shields.io/badge/Elevate_Labs-Task_1-6C47FF?style=for-the-badge)

[Features](#-features) • [Preview](#-preview) • [Quick Start](#-quick-start) • [How It Works](#-how-it-works) • [Author](#-author)

</div>

---

## 📖 Overview

A menu-driven calculator built in pure Python as **Task 1 of the Python Developer Internship at Elevate Labs**. It focuses on readable code, a friendly interface and safe handling of bad input.

## ✨ Features

| Feature | Description |
|---|---|
| ➕ **Six operations** | Addition, subtraction, multiplication, division, modulus and power |
| 🔁 **Continuous session** | Keeps running until you choose to quit |
| 🛡️ **Error handling** | Catches invalid input, division by zero and oversized results |
| 📜 **History** | Lists every calculation from the current session |
| 💾 **Answer memory** | Type `ans` to reuse the last result |
| 🎨 **Coloured interface** | ANSI colours, with no external libraries |

## 📸 Preview

<div align="center">

![Calculator running in the terminal](screenshot.png)

</div>

## 🚀 Quick Start

```bash
git clone https://github.com/yaswanthhari/python-calculator.git
cd python-calculator
python calculator.py
```

## 🎮 Usage

| Key | Action | Example |
|:---:|---|---|
| `1` | Addition | `8 + 2 = 10` |
| `2` | Subtraction | `8 - 2 = 6` |
| `3` | Multiplication | `8 * 2 = 16` |
| `4` | Division | `8 / 2 = 4` |
| `5` | Modulus | `8 % 3 = 2` |
| `6` | Power | `8 ** 2 = 64` |
| `h` | Show history | |
| `q` | Quit | |

## ⚙️ How It Works

```mermaid
flowchart TD
    A([Start]) --> B[Show menu]
    B --> C{Choice?}
    C -->|1 to 6| D[Read two numbers]
    D --> E{Valid operation?}
    E -->|Yes| F[Show result and save to history]
    E -->|No| G[Show error message]
    F --> B
    G --> B
    C -->|h| H[Show history]
    H --> B
    C -->|q| I([Exit])
    C -->|Other| B
```

## 🧠 Concepts Demonstrated

- **Functions:** one for each operation
- **Loops:** the main menu and input validation
- **Conditionals:** menu choice handling
- **Dictionary dispatch:** maps each menu option to its function
- **Exception handling:** clear messages instead of crashes

## 📁 Project Structure

```
python-calculator/
├── calculator.py     # Application code
├── screenshot.png    # Terminal preview
└── README.md         # Documentation
```

## 👤 Author

**T Yaswanth Hari**
B.Tech, Siddharth Institute of Engineering & Technology, Puttur

[![GitHub](https://img.shields.io/badge/GitHub-yaswanthhari-181717?style=flat-square&logo=github)](https://github.com/yaswanthhari)

---

<div align="center">

⭐ **If you found this project useful, consider giving it a star!**

</div>
