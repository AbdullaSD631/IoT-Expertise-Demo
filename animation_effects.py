"""
Animation effects module for Abdulla Syed's IoT Expertise Demo
Handles all terminal-based animation effects
"""

import random
import time
import os

def print_separator():
    """Print a visual separator."""
    print("\n" + "="*60 + "\n")

def matrix_effect_pycharm(duration=3):
    """Matrix-style effect that works in PyCharm."""
    symbols = '01010101abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()'
    
    print("Initializing secure connection...")
    time.sleep(1)
    
    end_time = time.time() + duration
    while time.time() < end_time:
        line = ''.join(random.choice(symbols) for _ in range(50))
        print(line)
        time.sleep(0.1)

def decrypt_effect_pycharm(encrypted, decrypted):
    """Decryption effect that works in PyCharm."""
    print(f"Encrypted: {encrypted}")
    print("Decrypting: ", end="")
    
    for i in range(len(decrypted)):
        # Show progress with dots
        progress = "." * (i % 4)
        print(f"\rDecrypting: {progress}", end="")
        time.sleep(0.1)
    
    print(f"\rDecrypted: {decrypted}")

def success_animation_pycharm():
    """Success animation that works in PyCharm."""
    print_separator()
    print("ACCESS GRANTED")
    print("PROFILE UNLOCKED")
    print_separator()
    
    # Celebration symbols animation
    symbols = ["★", "✨", "⚡", "🔓", "🔒", "🔑"]
    for i in range(10):
        symbol = random.choice(symbols)
        print(f"\rSecurity Verified {symbol * (i % 4)}", end="")
        time.sleep(0.2)
    
    print("\n")

def failure_animation_pycharm():
    """Failure animation that works in PyCharm."""
    print_separator()
    print("ACCESS DENIED")
    print("INTRUSION DETECTED")
    print_separator()
    
    # Error symbols animation
    symbols = ["💥", "🚫", "⚠️", "❌", "🔒"]
    for i in range(5):
        symbol = random.choice(symbols)
        print(f"\rSecurity Breach {symbol * (i % 3)}", end="")
        time.sleep(0.3)
    
    print("\n")