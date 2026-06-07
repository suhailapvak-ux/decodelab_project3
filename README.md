# DecodeLabs Project 3 — Secure Random Password Generator

This project is a secure password generator built for DecodeLabs Project 3.
It follows NIST 2024 (SP 800-63-4) guidelines by using the Python `secrets` module
and strong character pools from the `string` module.

## Features

- Uses `secrets.choice()` for cryptographically secure randomness
- Builds the password pool from `string.ascii_letters`, `string.digits`, and `string.punctuation`
- Validates user input and warns when the password length is too short
- Prints password entropy in bits and labels strength as Weak/Fair/Strong/Excellent
- Supports repeated generation until the user types `quit`

## Usage

```powershell
python password_generator.py
```

Enter the desired password length when prompted.
Type `quit` to exit the program.

## Notes

- NIST recommends 15 or more characters for strong passwords.
- The program rejects zero or negative lengths.
- Passwords are generated using a secure, OS-backed random source.

