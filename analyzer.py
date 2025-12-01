import math
import re

def calculate_entropy(password):
    """Calculates the entropy of the password."""
    if not password:
        return 0
    
    pool_size = 0
    if re.search(r'[a-z]', password):
        pool_size += 26
    if re.search(r'[A-Z]', password):
        pool_size += 26
    if re.search(r'[0-9]', password):
        pool_size += 10
    if re.search(r'[^a-zA-Z0-9]', password):
        pool_size += 32  # Approximate special chars
    
    if pool_size == 0:
        return 0
        
    entropy = len(password) * math.log2(pool_size)
    return round(entropy, 2)

def detect_patterns(password):
    """Detects common patterns and weaknesses."""
    weaknesses = []
    
    if len(password) < 8:
        weaknesses.append("Password is too short (less than 8 characters).")
        
    if password.lower() in ["password", "123456", "qwerty", "admin", "welcome"]:
        weaknesses.append("Commonly used password detected.")
        
    if re.search(r'(.)\1{2,}', password):
        weaknesses.append("Contains repeated characters (e.g., 'aaa').")
        
    if re.search(r'^[a-zA-Z]+$', password):
        weaknesses.append("Contains only letters.")
        
    if re.search(r'^[0-9]+$', password):
        weaknesses.append("Contains only numbers.")
        
    # Check for sequential characters (basic check)
    for i in range(len(password) - 2):
        if password[i:i+3].isdigit():
             if int(password[i+1]) == int(password[i]) + 1 and int(password[i+2]) == int(password[i]) + 2:
                 weaknesses.append("Contains sequential numbers.")
                 break
                 
    return weaknesses

def generate_suggestions(password, weaknesses):
    """Generates suggestions for improvement."""
    suggestions = []
    
    if "Password is too short (less than 8 characters)." in weaknesses:
        suggestions.append("Increase the length to at least 12 characters.")
        
    if not re.search(r'[A-Z]', password):
        suggestions.append("Add uppercase letters.")
        
    if not re.search(r'[a-z]', password):
        suggestions.append("Add lowercase letters.")
        
    if not re.search(r'[0-9]', password):
        suggestions.append("Add numbers.")
        
    if not re.search(r'[^a-zA-Z0-9]', password):
        suggestions.append("Add special characters (e.g., !, @, #, $).")
        
    if not suggestions and not weaknesses:
        suggestions.append("Password looks good! Consider using a password manager.")
        
    return suggestions

def calculate_score(entropy, weaknesses):
    """Calculates a score from 0 to 100."""
    score = entropy
    
    # Penalize for weaknesses
    score -= len(weaknesses) * 10
    
    # Cap score
    if score < 0:
        score = 0
    if score > 100:
        score = 100
        
    # Adjust based on length if very short but high entropy (unlikely but possible)
    if entropy < 20:
        score = min(score, 20)
        
    return int(score)

def analyze_password(password):
    entropy = calculate_entropy(password)
    weaknesses = detect_patterns(password)
    suggestions = generate_suggestions(password, weaknesses)
    score = calculate_score(entropy, weaknesses)
    
    return {
        "score": score,
        "entropy": entropy,
        "weaknesses": weaknesses,
        "suggestions": suggestions
    }
