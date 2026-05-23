"""
Password Strength Checker
Cybersecurity Project
"""

import re
import math
import string


def check_length(password):
    """Check password length and return score."""
    length = len(password)
    if length < 6:
        return 0, "Too short (minimum 6 characters)"
    elif length < 8:
        return 1, "Short (8+ characters recommended)"
    elif length < 12:
        return 2, "Moderate length"
    elif length < 16:
        return 3, "Good length"
    else:
        return 4, "Excellent length"


def check_character_variety(password):
    """Check character variety and return score + feedback."""
    score = 0
    feedback = []

    has_lower = bool(re.search(r'[a-z]', password))
    has_upper = bool(re.search(r'[A-Z]', password))
    has_digit = bool(re.search(r'\d', password))
    has_special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>_\-+=\[\]\\;\'`~/]', password))

    if has_lower:
        score += 1
    else:
        feedback.append("Add lowercase letters (a-z)")

    if has_upper:
        score += 1
    else:
        feedback.append("Add uppercase letters (A-Z)")

    if has_digit:
        score += 1
    else:
        feedback.append("Add numbers (0-9)")

    if has_special:
        score += 1
    else:
        feedback.append("Add special characters (!@#$%...)")

    return score, feedback


def check_common_passwords(password):
    """Check against a list of common passwords."""
    common_passwords = [
        "password", "123456", "password123", "admin", "letmein",
        "qwerty", "abc123", "monkey", "1234567890", "password1",
        "iloveyou", "sunshine", "princess", "welcome", "shadow",
        "dragon", "master", "hello", "login", "pass", "test",
        "12345", "123456789", "qwerty123", "1q2w3e4r", "superman",
        "batman", "football", "baseball", "soccer", "hockey",
    ]
    if password.lower() in common_passwords:
        return True
    return False


def check_repeated_patterns(password):
    """Detect repeated characters or keyboard patterns."""
    issues = []

    # Check for 3+ repeated characters
    if re.search(r'(.)\1{2,}', password):
        issues.append("Avoid repeating the same character 3+ times (e.g., 'aaa')")

    # Check for sequential numbers
    sequences = ["0123456789", "9876543210"]
    for seq in sequences:
        for i in range(len(seq) - 2):
            if seq[i:i+3] in password:
                issues.append("Avoid sequential numbers (e.g., '123', '321')")
                break

    # Check for sequential letters
    alpha_seq = string.ascii_lowercase
    alpha_seq_rev = alpha_seq[::-1]
    for i in range(len(alpha_seq) - 2):
        if alpha_seq[i:i+3] in password.lower():
            issues.append("Avoid sequential letters (e.g., 'abc', 'xyz')")
            break
        if alpha_seq_rev[i:i+3] in password.lower():
            issues.append("Avoid sequential letters (e.g., 'cba', 'zyx')")
            break

    # Common keyboard patterns
    keyboard_patterns = ["qwerty", "asdfgh", "zxcvbn", "qweasd", "1qaz", "2wsx"]
    for pattern in keyboard_patterns:
        if pattern in password.lower():
            issues.append(f"Avoid keyboard patterns (e.g., '{pattern}')")
            break

    return issues


def calculate_entropy(password):
    """Calculate password entropy in bits."""
    charset_size = 0
    if re.search(r'[a-z]', password):
        charset_size += 26
    if re.search(r'[A-Z]', password):
        charset_size += 26
    if re.search(r'\d', password):
        charset_size += 10
    if re.search(r'[!@#$%^&*(),.?":{}|<>_\-+=\[\]\\;\'`~/]', password):
        charset_size += 32

    if charset_size == 0:
        return 0

    entropy = len(password) * math.log2(charset_size)
    return round(entropy, 2)


def estimate_crack_time(entropy):
    """Estimate time to crack password using brute force."""
    # Assuming 10 billion (10^10) guesses per second (modern GPU)
    guesses_per_second = 10_000_000_000
    total_combinations = 2 ** entropy

    seconds = total_combinations / guesses_per_second

    if seconds < 1:
        return "Less than a second"
    elif seconds < 60:
        return f"{int(seconds)} seconds"
    elif seconds < 3600:
        return f"{int(seconds / 60)} minutes"
    elif seconds < 86400:
        return f"{int(seconds / 3600)} hours"
    elif seconds < 31536000:
        return f"{int(seconds / 86400)} days"
    elif seconds < 3153600000:
        return f"{int(seconds / 31536000)} years"
    elif seconds < 3.154e12:
        return f"{int(seconds / 3.154e9)} thousand years"
    else:
        return "Millions+ years (virtually uncrackable)"


def get_strength_label(total_score):
    """Return strength label based on total score."""
    if total_score <= 2:
        return "VERY WEAK", "🔴"
    elif total_score <= 4:
        return "WEAK", "🟠"
    elif total_score <= 6:
        return "MODERATE", "🟡"
    elif total_score <= 8:
        return "STRONG", "🟢"
    else:
        return "VERY STRONG", "🔵"


def check_password_strength(password):
    """Main function to check password strength."""
    print("\n" + "=" * 55)
    print("        🔐 PASSWORD STRENGTH CHECKER")
    print("=" * 55)
    print(f"  Password : {'*' * len(password)}  (length: {len(password)})")
    print("=" * 55)

    total_score = 0
    all_feedback = []

    
    if check_common_passwords(password):
        print("\n⚠️  WARNING: This is a VERY COMMON password!")
        print("   It would be cracked instantly. Please choose another.")
        print("\n" + "=" * 55)
        return

    
    length_score, length_msg = check_length(password)
    total_score += length_score
    print(f"\n📏 Length Check       : {len(password)} chars — {length_msg}")
    if length_score < 2:
        all_feedback.append(f"Increase password length to at least 12 characters")

    
    variety_score, variety_feedback = check_character_variety(password)
    total_score += variety_score
    print(f"🔡 Character Variety  : {variety_score}/4 types used")
    if variety_feedback:
        all_feedback.extend(variety_feedback)

    
    pattern_issues = check_repeated_patterns(password)
    if pattern_issues:
        print(f" Pattern Issues     : {len(pattern_issues)} issue(s) found")
        total_score -= len(pattern_issues)
        all_feedback.extend(pattern_issues)
    else:
        print(f" Pattern Issues     : None — Good!")

    
    entropy = calculate_entropy(password)
    crack_time = estimate_crack_time(entropy)
    print(f"Entropy            : {entropy} bits")
    print(f" Est. Crack Time    : {crack_time}")

    if entropy < 28:
        total_score -= 1
    elif entropy >= 60:
        total_score += 1

    
    total_score = max(0, min(total_score, 10))

    
    strength_label, emoji = get_strength_label(total_score)
    print(f"\n{emoji} Overall Strength  : {strength_label}  (Score: {total_score}/10)")

    
    filled = int((total_score / 10) * 20)
    bar = "█" * filled + "░" * (20 - filled)
    print(f"   [{bar}]")


    if all_feedback:
        print("\n Suggestions to Improve:")
        for i, tip in enumerate(all_feedback, 1):
            print(f"   {i}. {tip}")
    else:
        print("\n Great password! No major issues found.")

    print("\n" + "=" * 55)


def main():
    print("\n Welcome to the Password Strength Checker")
    print("   (Type 'quit' to exit)\n")

    while True:
        password = input("Enter a password to check: ")
        if password.lower() == 'quit':
            print("\nGoodbye! Stay secure! 🔒\n")
            break
        if not password:
            print(" Please enter a password.\n")
            continue
        check_password_strength(password)
        print()


if __name__ == "__main__":
    main()
