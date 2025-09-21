"""
Encryption module for Abdulla Syed's IoT Expertise Demo
Handles text scrambling and obfuscation
"""

import random

def scramble_text(text):
    """Encrypts text by replacing alphanumerics with random symbols."""
    symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?/`~"
    return ''.join(random.choice(symbols) if c.isalnum() else c for c in text)

def obfuscate_path(path):
    """Scrambles the image path to simulate encrypted file access."""
    return scramble_text(path)