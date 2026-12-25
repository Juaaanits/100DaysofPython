# Day 10: Calculator

**Level:** Beginner · **Status:** ✅ Done

A console calculator that chains results: keep calculating with the last answer, start a new calculation or exit.

## 📸 Demo

> Add a screenshot or GIF of this project to [`screenshots/`](screenshots/), then delete the `<!-- -->` around the image below.

<!-- ![Day 10 demo](screenshots/demo.png) -->

## 🧠 What I learned

- Functions with outputs (`return`)
- Print vs. return
- Storing functions in a dictionary (`operator` module)
- Nested `while` loops, and `break` vs. `return`
- Input validation with `try` / `except`

## ▶️ How to run

From inside this folder (`day10/`):

```bash
python main.py
```

## 📁 Files

- `art.py`
- `main.py`

## 📝 Notes

- Fixed a bug where typing `n` printed "Goodbye." and then started over. `break` only left the inner loop, so it now uses `return` to end the program.
- Removed a recursive `calculator()` call for `new`. Breaking out to the outer loop starts a new calculation without nesting calls.
- Whole numbers print without `.0` (`61`, not `61.0`), and an invalid answer to the continue question asks again instead of exiting.
