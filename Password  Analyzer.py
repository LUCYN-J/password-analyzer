import re
import math

# Common weak passwords (you can expand this list or load from a file)
weak_passwords = ["password", "123456", "qwerty", "letmein", "admin", "welcome"]

def password_strength_analyzer(password):
    score = 0
    feedback = []

    # 1. Length check
    if len(password) >= 12:
        score += 2
        feedback.append("✅ Good length (12+ characters).")
    elif len(password) >= 8:
        score += 1
        feedback.append("⚠️ Consider making it longer (12+ recommended).")
    else:
        feedback.append("❌ Too short, minimum 8 characters required.")

    # 2. Character diversity
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("❌ Add uppercase letters.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("❌ Add lowercase letters.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("❌ Add digits.")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        feedback.append("❌ Add special characters (!@#$%).")

    # 3. Weak password check
    if password.lower() in weak_passwords:
        feedback.append("❌ This is a common weak password!")
        score = 0  # override score if it's too weak

    # 4. Crack time estimation (simplified)
    charset_size = 0
    if re.search(r"[A-Z]", password): charset_size += 26
    if re.search(r"[a-z]", password): charset_size += 26
    if re.search(r"[0-9]", password): charset_size += 10
    if re.search(r"[^A-Za-z0-9]", password): charset_size += 32  # approx special chars

    combinations = charset_size ** len(password)
    guesses_per_second = 1e9  # assume attacker can try 1 billion guesses/sec
    seconds_to_crack = combinations / guesses_per_second

    # Convert to human-readable time
    if seconds_to_crack < 60:
        crack_time = f"{seconds_to_crack:.2f} seconds"
    elif seconds_to_crack < 3600:
        crack_time = f"{seconds_to_crack/60:.2f} minutes"
    elif seconds_to_crack < 86400:
        crack_time = f"{seconds_to_crack/3600:.2f} hours"
    elif seconds_to_crack < 31536000:
        crack_time = f"{seconds_to_crack/86400:.2f} days"
    else:
        crack_time = f"{seconds_to_crack/31536000:.2f} years"

    # Final verdict
    if score >= 6:
        verdict = "🔒 Strong password"
    elif score >= 4:
        verdict = "🛡️ Moderate password"
    else:
        verdict = "⚠️ Weak password"

    return {
        "Password": password,
        "Score": score,
        "Verdict": verdict,
        "Estimated crack time": crack_time,
        "Feedback": feedback
    }

# Example usage
if __name__ == "__main__":
    pwd = input("Enter a password to analyze: ")
    result = password_strength_analyzer(pwd)
    print("\n--- Password Analysis ---")
    for key, value in result.items():
        if isinstance(value, list):
            for f in value:
                print(f"- {f}")
        else:
            print(f"{key}: {value}")
