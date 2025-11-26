# Password Strength Analyzer

A professional, educational tool for analyzing password strength with realistic security rules. Features both a command-line interface (CLI) and a Flask-based web UI.

## 🎯 Features

- **Rule-Based Scoring (0–100)** with verdicts: weak, medium, strong
- **Detects:**
  - Common passwords (with leetspeak normalization, e.g., `P@ssw0rd` ≈ `password`)
  - Length and character variety (lowercase, uppercase, digits, symbols)
  - Sequential patterns (1234, abcd, qwerty)
  - Repeated characters (aaa, 1111)
  - Low character diversity
- **CLI Mode** with JSON output option
- **Web UI** built with Flask for interactive analysis
- **Local Evaluation** – passwords are not stored or transmitted
- **Type Hints** and clean code structure suitable for portfolio

## 🔒 Security & Privacy Notice

**This tool is for educational purposes only.**

- Passwords entered are evaluated **locally** on your machine
- **No passwords are stored, logged, or transmitted** by this tool
- For real accounts, use unique, strong passwords and consider a reputable password manager

## 📋 Requirements

- Python 3.10 or higher
- Flask (for Web UI): `pip install flask`

## 🚀 Installation & Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/password-strength-analyzer.git
cd password-strength-analyzer

# Install Flask (required for web UI)
pip install flask

# Verify Python version
python --version  # Must be 3.10+
```

## 💻 Usage – CLI

### Basic Usage

```bash
# Evaluate a password directly
python strength.py "MyP@ssw0rd!"

# Prompt securely for password (password won't be visible)
python strength.py

# Output as JSON
python strength.py "MyP@ssw0rd!" --json

# Specify custom common passwords file
python strength.py --common-list /path/to/passwords.txt
```

### CLI Output Example

```
Score: 85/100 (STRONG)

Reasons:
  + Excellent length (16+ characters).
  + Excellent character variety (lower/upper/digits/symbols).
  + Good balance of length and variety without obvious weaknesses.

Note: This evaluation is local. The password is not stored or transmitted.
```

### CLI JSON Output

```bash
$ python strength.py "Correct-Horse-Battery-Staple!" --json
{
  "score": 92,
  "verdict": "strong",
  "reasons": [
    "Excellent length (16+ characters).",
    "Good character variety (2 types).",
    "Good balance of length and variety without obvious weaknesses."
  ],
  "warnings": []
}
```

## 🌐 Web UI

### Launch the Web Server

```bash
# Start on default (127.0.0.1:5000)
python strength.py --web

# Specify host and port
python strength.py --web --host 0.0.0.0 --port 8080
```

Then open your browser to `http://127.0.0.1:5000`.

### Web UI Features

- Clean, gradient-based interface
- Real-time password strength visualization with color-coded bar (red/yellow/green)
- Instant feedback on strengths and concerns
- Mobile-responsive design

## 📊 Scoring Rules

The tool evaluates passwords across multiple dimensions:

### Length
- **16+ characters:** +45 points ("Excellent length")
- **12–15 characters:** +35 points ("Strong length")
- **8–11 characters:** +20 points ("Moderate length")
- **1–7 characters:** +5 points + warning
- **0 characters:** No bonus + warning

### Character Variety
- **4 types** (lower/upper/digit/symbol): +30 points
- **3 types:** +20 points
- **2 types:** +10 points
- **1 type:** No bonus + warning
- **0 types:** Warning

### Common Passwords
- If password (or leetspeak variant) matches common list: **–50 points** + warning

### Sequential Patterns
- Detects: `1234`, `abcd`, `qwerty`, etc.
- Penalty: **–20 points** + warning

### Repeated Characters
- `aaa`, `1111`, etc. (3+ consecutive):
- Penalty: **–10 points** + warning

### Character Diversity
- If unique characters ≤ max(2, len/3): **–15 points** + warning

### Positive Boost
- Length ≥ 12 + variety ≥ 3 + not common: **+5 points** bonus

### Final Verdict
- **≥80:** Strong
- **50–79:** Medium
- **<50:** Weak

## 🛠️ Project Structure

```
password-strength-analyzer/
├── strength.py                 # Main CLI + Web UI (single file)
├── common_passwords.txt        # Common passwords database
└── README.md                   # This file
```

## 📝 Customization

### Add More Common Passwords

Edit `common_passwords.txt` to add more passwords to check against:

```text
mypassword
letmeinfirewalls
password123
... (one per line)
```

### Deploy Web UI

The web UI is designed to be deployable on services like:
- Heroku
- PythonAnywhere
- AWS Lambda + API Gateway
- Docker containers

Example Docker deployment:

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install flask
CMD ["python", "strength.py", "--web", "--host", "0.0.0.0", "--port", "5000"]
```

## 🔧 Advanced Usage

### Use with a Password Manager

Integrate the CLI into password generation workflows:

```bash
# Generate password and test it
MY_PASSWORD=$(your-generator); python strength.py "$MY_PASSWORD" --json
```

### Batch Testing

```bash
# Test multiple passwords
for pass in "password1" "P@ssw0rd!" "SuperSecure123!"; do
  echo "Testing: $pass"
  python strength.py "$pass" --json | jq .score
done
```

## 🚀 Extending the Project

Here are ideas for enhancement:

1. **Advanced Pattern Detection**
   - Dictionary word detection (check if password contains dictionary words)
   - Keyboard walks (e.g., `asdfghjkl`)
   - Spatiotemporal patterns

2. **API Endpoint**
   - Add Flask route `/api/score` accepting JSON POST requests
   - Enable integration with other tools

3. **Multi-Language Support (i18n)**
   - Localize feedback messages (English, Spanish, French, etc.)
   - Use `gettext` or similar library

4. **Client-Side Analysis**
   - Add JavaScript for instant feedback without server round-trip
   - Hybrid model: basic checks client-side, deep analysis server-side

5. **Enhanced Database**
   - Load common passwords from external sources (e.g., Have I Been Pwned API)
   - Support for industry-specific dictionaries

6. **Testing & Metrics**
   - Add unit tests (pytest)
   - Performance benchmarks
   - Coverage reports

7. **Machine Learning**
   - Train a model on password datasets for more nuanced scoring
   - Anomaly detection for unusual patterns

## 📄 License

Educational use. Modify and distribute freely for learning purposes.

## 👤 Author Notes

This project is designed as a portfolio piece for junior security engineers. It demonstrates:

- Clean Python code with type hints and dataclasses
- Integration of CLI and web interfaces in a single file
- Security awareness (local evaluation, no data transmission)
- Realistic password validation rules
- Professional documentation and code structure

Feel free to fork, improve, and showcase this in your portfolio!

---

**Last Updated:** November 2025  
**Python Version:** 3.10+  
**Status:** Production-Ready Educational Tool
