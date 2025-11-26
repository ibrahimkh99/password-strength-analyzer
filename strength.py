#!/usr/bin/env python3
"""
Password Strength Analyzer - CLI and Web UI Tool

A professional tool for analyzing password strength with realistic security rules.
Includes both command-line and Flask-based web interfaces.

Educational purposes only. Passwords are not stored or transmitted.
"""

import argparse
import getpass
import json
import re
import string
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Set


@dataclass
class PasswordScore:
    """Result of password strength analysis."""
    score: int
    verdict: str
    reasons: list[str]
    warnings: list[str]


# Leetspeak normalization mapping
LEETSPEAK_MAP = {
    "0": "o",
    "1": "l",
    "3": "e",
    "4": "a",
    "@": "a",
    "5": "s",
    "$": "s",
    "7": "t",
    "8": "b",
    "!": "i",
}

# Sequential patterns to detect
SEQUENTIAL_PATTERNS = [
    "abcdefghijklmnopqrstuvwxyz",
    "0123456789",
    "qwertyuiopasdfghjklzxcvbnm",
]


def load_common_passwords(path: str) -> Set[str]:
    """
    Load common passwords from a file.
    
    Args:
        path: Path to the common_passwords.txt file.
    
    Returns:
        A set of lowercased common passwords. Returns empty set if file not found.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return {line.strip().lower() for line in f if line.strip()}
    except FileNotFoundError:
        return set()


def normalize_leetspeak(password: str) -> str:
    """
    Convert leetspeak characters to their text equivalents.
    
    Args:
        password: The password to normalize.
    
    Returns:
        Normalized password with leetspeak converted to regular characters.
    """
    normalized = password.lower()
    for leet_char, normal_char in LEETSPEAK_MAP.items():
        normalized = normalized.replace(leet_char, normal_char)
    return normalized


def has_sequential_pattern(pw: str, min_len: int = 4) -> bool:
    """
    Detect if password contains sequential patterns (e.g., 1234, abcd, qwerty).
    
    Args:
        pw: The password to check.
        min_len: Minimum sequence length to flag as suspicious.
    
    Returns:
        True if a sequential pattern is found, False otherwise.
    """
    pw_lower = pw.lower()
    for pattern in SEQUENTIAL_PATTERNS:
        for i in range(len(pattern) - min_len + 1):
            substring = pattern[i:i + min_len]
            if substring in pw_lower:
                return True
    return False


def has_repeated_chars(pw: str, count: int = 3) -> bool:
    """
    Detect if password contains repeated consecutive characters (e.g., aaa, 1111).
    
    Args:
        pw: The password to check.
        count: Minimum number of consecutive repeated characters to flag.
    
    Returns:
        True if repeated pattern found, False otherwise.
    """
    for char in pw:
        if char * count in pw:
            return True
    return False


def score_password(password: str, common_passwords: Set[str]) -> PasswordScore:
    """
    Score a password based on realistic security rules.
    
    Args:
        password: The password to score.
        common_passwords: Set of common passwords to check against.
    
    Returns:
        PasswordScore object with score (0-100), verdict, reasons, and warnings.
    """
    score = 0
    reasons = []
    warnings = []
    
    # Handle empty password
    if not password:
        warnings.append("Password is empty.")
        return PasswordScore(score=0, verdict="weak", reasons=reasons, warnings=warnings)
    
    # ========== LENGTH SCORING ==========
    pw_len = len(password)
    if pw_len >= 16:
        score += 45
        reasons.append("Excellent length (16+ characters).")
    elif pw_len >= 12:
        score += 35
        reasons.append("Strong length (12-15 characters).")
    elif pw_len >= 8:
        score += 20
        reasons.append("Moderate length (8-11 characters).")
    elif pw_len >= 1:
        score += 5
        warnings.append("Password is short; aim for at least 12 characters.")
    
    # ========== CHARACTER VARIETY SCORING ==========
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)
    
    variety_count = sum([has_lower, has_upper, has_digit, has_symbol])
    
    if variety_count == 0:
        warnings.append("Password has no recognizable characters.")
    elif variety_count == 1:
        warnings.append("Password uses only one character type. Add uppercase, digits, or symbols.")
    elif variety_count == 2:
        score += 10
        reasons.append("Good character variety (2 types).")
    elif variety_count == 3:
        score += 20
        reasons.append("Excellent character variety (3 types).")
    elif variety_count == 4:
        score += 30
        reasons.append("Excellent character variety (lower/upper/digits/symbols).")
    
    # ========== COMMON PASSWORD DETECTION (with Leetspeak) ==========
    lower_pw = password.lower()
    leet_normalized = normalize_leetspeak(password)
    
    if lower_pw in common_passwords or leet_normalized in common_passwords:
        score -= 50
        warnings.append(
            "Password (or its leetspeak variant) appears in common-password lists. "
            "Such passwords are extremely unsafe."
        )
    
    # ========== SEQUENTIAL PATTERN DETECTION ==========
    if has_sequential_pattern(password):
        score -= 20
        warnings.append(
            "Password contains sequential patterns (e.g., 1234, abcd, qwerty). "
            "Avoid predictable sequences."
        )
    
    # ========== REPEATED CHARACTERS ==========
    if has_repeated_chars(password, count=3):
        score -= 10
        warnings.append(
            "Contains repeated characters (e.g., 'aaa' or '1111'); "
            "this makes guessing easier."
        )
    
    # ========== UNIQUE CHARACTER DIVERSITY ==========
    unique_chars = len(set(password))
    min_unique = max(2, len(password) // 3)
    if unique_chars <= min_unique:
        score -= 15
        warnings.append(
            f"Low character diversity: only {unique_chars} unique characters. "
            "Use more varied characters."
        )
    
    # ========== POSITIVE COMBO BOOST ==========
    if pw_len >= 12 and variety_count >= 3 and lower_pw not in common_passwords:
        score += 5
        reasons.append("Good balance of length and variety without obvious weaknesses.")
    
    # ========== CLAMP SCORE AND DETERMINE VERDICT ==========
    score = max(0, min(100, score))
    
    if score >= 80:
        verdict = "strong"
    elif score >= 50:
        verdict = "medium"
    else:
        verdict = "weak"
    
    return PasswordScore(score=score, verdict=verdict, reasons=reasons, warnings=warnings)


def run_cli(args: argparse.Namespace) -> None:
    """
    Run the CLI interface for password strength analysis.
    
    Args:
        args: Parsed command-line arguments.
    """
    # Get the password
    if args.password:
        password = args.password
    else:
        password = getpass.getpass("Enter password to evaluate: ")
    
    # Load common passwords
    common_passwords = load_common_passwords(args.common_list)
    
    # Score the password
    result = score_password(password, common_passwords)
    
    # Output results
    if args.json:
        output = {
            "score": result.score,
            "verdict": result.verdict,
            "reasons": result.reasons,
            "warnings": result.warnings,
        }
        print(json.dumps(output, indent=2))
    else:
        # Human-readable output
        verdict_display = result.verdict.upper()
        print(f"\nScore: {result.score}/100 ({verdict_display})\n")
        
        if result.reasons:
            print("Reasons:")
            for reason in result.reasons:
                print(f"  + {reason}")
        
        if result.warnings:
            print("\nWarnings:")
            for warning in result.warnings:
                print(f"  ! {warning}")
        
        print("\nNote: This evaluation is local. The password is not stored or transmitted.\n")


def run_web(args: argparse.Namespace) -> None:
    """
    Run the Flask web UI for password strength analysis.
    
    Args:
        args: Parsed command-line arguments.
    """
    try:
        from flask import Flask, request, render_template_string
    except ImportError:
        print("Flask is not installed. Install it with: pip install flask")
        sys.exit(1)
    
    app = Flask(__name__)
    common_passwords = load_common_passwords(args.common_list)
    
    html_template = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Password Strength Analyzer</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 20px;
            }
            
            .container {
                background: white;
                border-radius: 10px;
                box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
                padding: 40px;
                max-width: 500px;
                width: 100%;
            }
            
            h1 {
                color: #333;
                margin-bottom: 10px;
                font-size: 28px;
            }
            
            .description {
                color: #666;
                font-size: 14px;
                margin-bottom: 30px;
                line-height: 1.6;
            }
            
            .form-group {
                margin-bottom: 20px;
            }
            
            label {
                display: block;
                margin-bottom: 8px;
                color: #333;
                font-weight: 600;
                font-size: 14px;
            }
            
            input[type="password"], input[type="text"] {
                width: 100%;
                padding: 12px;
                border: 2px solid #e0e0e0;
                border-radius: 6px;
                font-size: 16px;
                transition: border-color 0.3s;
            }
            
            input[type="password"]:focus, input[type="text"]:focus {
                outline: none;
                border-color: #667eea;
            }
            
            button {
                width: 100%;
                padding: 12px;
                background: #667eea;
                color: white;
                border: none;
                border-radius: 6px;
                font-size: 16px;
                font-weight: 600;
                cursor: pointer;
                transition: background 0.3s;
            }
            
            button:hover {
                background: #5568d3;
            }
            
            .result {
                margin-top: 40px;
                padding-top: 30px;
                border-top: 2px solid #e0e0e0;
            }
            
            .score-bar-container {
                background: #f0f0f0;
                border-radius: 6px;
                height: 30px;
                margin-bottom: 15px;
                overflow: hidden;
            }
            
            .score-bar {
                height: 100%;
                transition: width 0.3s, background-color 0.3s;
                display: flex;
                align-items: center;
                justify-content: center;
                color: white;
                font-weight: 600;
                font-size: 12px;
            }
            
            .score-bar.weak {
                background-color: #e74c3c;
            }
            
            .score-bar.medium {
                background-color: #f39c12;
            }
            
            .score-bar.strong {
                background-color: #27ae60;
            }
            
            .score-text {
                font-size: 18px;
                font-weight: 600;
                color: #333;
                margin-bottom: 5px;
            }
            
            .verdict-text {
                font-size: 16px;
                color: #666;
                margin-bottom: 20px;
            }
            
            .verdict-text strong {
                font-weight: 600;
            }
            
            .reasons, .warnings {
                margin-bottom: 20px;
            }
            
            .reasons h3, .warnings h3 {
                font-size: 14px;
                color: #333;
                margin-bottom: 10px;
                font-weight: 600;
            }
            
            .reasons ul, .warnings ul {
                list-style: none;
                padding: 0;
            }
            
            .reasons li {
                padding: 6px 0;
                padding-left: 24px;
                color: #27ae60;
                position: relative;
                font-size: 14px;
            }
            
            .reasons li:before {
                content: "✓";
                position: absolute;
                left: 0;
                font-weight: bold;
            }
            
            .warnings li {
                padding: 6px 0;
                padding-left: 24px;
                color: #e74c3c;
                position: relative;
                font-size: 14px;
            }
            
            .warnings li:before {
                content: "⚠";
                position: absolute;
                left: 0;
            }
            
            .footer {
                margin-top: 30px;
                padding-top: 20px;
                border-top: 1px solid #e0e0e0;
                font-size: 12px;
                color: #999;
                line-height: 1.6;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🔐 Password Strength Analyzer</h1>
            <p class="description">
                Evaluate your password strength locally on this server. This tool is for educational purposes only.
            </p>
            
            <form method="post">
                <div class="form-group">
                    <label for="password">Password:</label>
                    <input type="password" id="password" name="password" placeholder="Enter password to evaluate" autofocus>
                </div>
                <button type="submit">Analyze Password</button>
            </form>
            
            {% if result %}
            <div class="result">
                <div class="score-bar-container">
                    <div class="score-bar {{ result.verdict }}" style="width: {{ result.score }}%;">
                        {% if result.score > 5 %}{{ result.score }}{% endif %}
                    </div>
                </div>
                <div class="score-text">Score: {{ result.score }}/100</div>
                <div class="verdict-text">
                    Verdict: <strong>{{ result.verdict.upper() }}</strong>
                </div>
                
                {% if result.reasons %}
                <div class="reasons">
                    <h3>Strengths:</h3>
                    <ul>
                        {% for reason in result.reasons %}
                        <li>{{ reason }}</li>
                        {% endfor %}
                    </ul>
                </div>
                {% endif %}
                
                {% if result.warnings %}
                <div class="warnings">
                    <h3>Concerns:</h3>
                    <ul>
                        {% for warning in result.warnings %}
                        <li>{{ warning }}</li>
                        {% endfor %}
                    </ul>
                </div>
                {% endif %}
            </div>
            {% endif %}
            
            <div class="footer">
                <strong>Security Notice:</strong> This tool is for educational purposes. Passwords entered are evaluated locally and <strong>not stored or transmitted</strong> by this tool. Always use unique, strong passwords and consider a reputable password manager for managing real accounts.
            </div>
        </div>
    </body>
    </html>
    """
    
    @app.route("/", methods=["GET", "POST"])
    def index():
        result = None
        if request.method == "POST":
            password = request.form.get("password", "")
            if password:
                result = score_password(password, common_passwords)
        
        return render_template_string(html_template, result=result)
    
    print(f"Starting web app on http://{args.host}:{args.port}")
    print("Press Ctrl+C to stop.\n")
    app.run(host=args.host, port=args.port, debug=False)


def main() -> None:
    """Parse arguments and run the appropriate interface (CLI or Web)."""
    parser = argparse.ArgumentParser(
        description="Password Strength Analyzer - Evaluate password security locally.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python strength.py "MyPassword123!"    # Simple evaluation
  python strength.py                      # Prompt securely for password
  python strength.py "pass" --json        # JSON output
  python strength.py --web                # Launch web UI
  python strength.py --web --port 8080    # Web UI on custom port
        """,
    )
    
    parser.add_argument(
        "password",
        nargs="?",
        default=None,
        help="Password to evaluate (if not provided, you'll be prompted securely).",
    )
    
    parser.add_argument(
        "--common-list",
        type=str,
        default="common_passwords.txt",
        help="Path to common passwords file (default: common_passwords.txt).",
    )
    
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output results as JSON instead of human-readable text.",
    )
    
    parser.add_argument(
        "--web",
        action="store_true",
        help="Run the Flask web UI instead of CLI.",
    )
    
    parser.add_argument(
        "--host",
        type=str,
        default="127.0.0.1",
        help="Host interface for web server (default: 127.0.0.1).",
    )
    
    parser.add_argument(
        "--port",
        type=int,
        default=5000,
        help="Port for web server (default: 5000).",
    )
    
    args = parser.parse_args()
    
    try:
        if args.web:
            run_web(args)
        else:
            run_cli(args)
    except KeyboardInterrupt:
        print("\n\nInterrupted. Exiting.")
        sys.exit(0)


if __name__ == "__main__":
    main()
