# Flask Two-Factor Auth

A Flask app that implements password login plus TOTP two-factor authentication: hashed passwords with Werkzeug, a per-user TOTP secret generated at signup with pyotp, and a provisioning URI you can add to any authenticator app.

## What it does

- Signup hashes the password and generates a TOTP secret for the user
- Returns a `otpauth://` provisioning URI, which is what an authenticator app reads
- Login checks the password first, then the six-digit code
- Users and secrets live in SQLAlchemy models over SQLite

## Stack

Python, Flask, Flask-SQLAlchemy, Werkzeug, pyotp.

## Running it

```bash
pip install -r requirments.txt
python app.py
```

(The requirements file name is misspelled in the repo. It is `requirments.txt`.)

## Known weaknesses

- The TOTP secret is stored in the database in plaintext. Anyone who can read the table can generate valid codes.
- No backup codes, no recovery flow, no replay protection on a used code.
- The JWT secret falls back to a placeholder if the environment variable is missing.
- SQLite and `app.run`, so it is a learning project, not a deployment.

## What I would do next

Encrypt the TOTP secret at rest, add single-use backup codes, reject a code that has already been used within its window, and move the whole thing behind a real WSGI server.
