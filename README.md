# 🔀 Day 04 — Conditionals in Python

![Day](https://img.shields.io/badge/Day-04%20of%2060-blue)
![Language](https://img.shields.io/badge/Language-Python-yellow)
![Level](https://img.shields.io/badge/Level-Beginner-green)
![Licence](https://img.shields.io/badge/Licence-MIT-lightgrey)

🎓 A tiny **grade checker tool** — enter marks and instantly get the grade, pass/fail result, and a remark. Built to learn `if`, `elif`, and `else` in Python.

## 👥 Who is this useful for?
Students who want to check their grade quickly, and beginners learning how programs make decisions with conditionals.

## ✨ Features
- Converts marks (0–100) into grades A+ to F
- Shows PASS ✅ / FAIL ❌ with a friendly remark
- Handles wrong input politely (letters, marks above 100)
- Works interactively or with a command-line value

## ▶️ How to run
```bash
python main.py        # asks for your marks
python main.py 85     # checks 85 directly
```

## 🖥️ Sample output
```text
Marks  : 85/100
Grade  : A
Result : PASS ✅
Remark : Very good!
```

## 📚 What you will learn
- `if` / `elif` / `else` chains for multiple conditions
- Comparison operators (`>=`, `<`, `>`)
- A one-line conditional expression (`"PASS" if marks >= 40 else "FAIL"`)
- Validating user input with `try` / `except`

## 🏋️ Practice exercise
Add a new rule: if marks are exactly 100, print `Perfect score! 🏆` as the remark. Then try changing the pass mark from 40 to 35.

## 🤝 Contributing / ideas to extend
Ideas: check grades for 5 subjects and show the average, add percentage + CGPA, or make a version for attendance eligibility. Fork it, try an idea, and open a pull request!

## 📄 Licence
MIT — free to use, copy, and modify. See [LICENSE](LICENSE).

---
🚀 **Day 4 of 60** in my 60-day GitHub series · Follow along: [@Abhi7849](https://github.com/Abhi7849)
