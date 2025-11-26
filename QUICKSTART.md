# Quick Start Guide

Get up and running with Password Strength Analyzer in minutes.

## 1. Install Python & Flask

Ensure you have Python 3.10+ installed:

```bash
python --version
```

Install Flask:

```bash
pip install -r requirements.txt
```

## 2. Run CLI Mode (Fastest)

### Evaluate a single password:

```bash
python strength.py "MySecurePassword123!"
```

### Output as JSON:

```bash
python strength.py "MySecurePassword123!" --json
```

### Prompt securely (password won't show):

```bash
python strength.py
```

### Use a custom common passwords file:

```bash
python strength.py --common-list /path/to/passwords.txt
```

## 3. Run Web UI

### Start the server:

```bash
python strength.py --web
```

### Open in browser:

```
http://127.0.0.1:5000
```

### Custom host/port:

```bash
python strength.py --web --host 0.0.0.0 --port 8080
```

## 4. Example Scenarios

### Batch test multiple passwords (CLI):

```bash
for pass in "password1" "P@ssw0rd!" "SuperSecure123!@#"; do
  echo "=== Testing: $pass ==="
  python strength.py "$pass" --json | jq .
done
```

### Test with a weak password:

```bash
$ python strength.py "abc123"

Score: 15/100 (WEAK)

Reasons:
  + Moderate length (8-11 characters).
  + Good character variety (2 types).

Warnings:
  ! Password is short; aim for at least 12 characters.
  ! Low character diversity: only 5 unique characters. Use more varied characters.

Note: This evaluation is local. The password is not stored or transmitted.
```

### Test with a strong password:

```bash
$ python strength.py "Tr0pical!Breeze#2025"

Score: 95/100 (STRONG)

Reasons:
  + Excellent length (16+ characters).
  + Excellent character variety (lower/upper/digits/symbols).
  + Good balance of length and variety without obvious weaknesses.

Note: This evaluation is local. The password is not stored or transmitted.
```

## 5. Troubleshooting

### "Flask is not installed" error

```bash
pip install flask
```

### "ModuleNotFoundError: No module named 'flask'"

Activate your virtual environment:

```bash
# Linux/Mac
source venv/bin/activate

# Windows
venv\Scripts\activate

# Then install
pip install -r requirements.txt
```

### Port 5000 already in use

Use a different port:

```bash
python strength.py --web --port 8080
```

### Password not being evaluated on web UI

Ensure:
1. The server is running (check terminal for "Running on http://...")
2. common_passwords.txt exists in the project directory
3. Browser cache is cleared

## 6. Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [CONTRIBUTING.md](CONTRIBUTING.md) to contribute
- Explore the source code in [strength.py](strength.py)
- Expand the common passwords list

## 7. File Structure

```
password-strength-analyzer/
├── strength.py                    # Main application (CLI + Web UI)
├── common_passwords.txt           # Common passwords database
├── requirements.txt               # Python dependencies
├── README.md                      # Full documentation
├── CONTRIBUTING.md                # Contribution guidelines
├── LICENSE                        # MIT License
├── QUICKSTART.md                  # This file
└── .github/
    └── workflows/
        └── tests.yml              # CI/CD pipeline
```

Enjoy analyzing passwords! 🔐
