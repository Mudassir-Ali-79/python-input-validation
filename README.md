# Python Input Validation & Edge-Case Handling

A collection of Python scripts focused on input validation, boundary checking, and string normalization.

## Scripts Included
 grade_calculator.py — Validates numeric bounds (0–100) and rejects negative or out-of-range inputs.
 password_strength.py — Verifies minimum character length and required special symbols.
 email_validator.py — Checks email format rules and valid domain suffixes.
 filename_checker.py — Normalizes letter case to identify file extensions accurately.
 palindrome_checker.py — Standardizes mixed-case strings to verify symmetrical text.

## Sample Test Cases
|         Script         | Sample Input      | Expected Output 
| `grade_calculator.py`  | `84` / `-5`       | `B` / `Invalid` 
| `password_strength.py` | `pass@123`        | `Strong` 
| `email_validator.py`   | `user@gmail.com`  | `Valid Email` 
| `filename_checker.py`  | `NOTES.TXT`       | `Text File` 
| `palindrome_checker.py` | `Madam`          | `Palindrome` 
