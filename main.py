"""
Main application file for Abdulla Syed's IoT Expertise Demo
Coordinates all modules and manages the demo flow
"""

import time
from encryption_module import obfuscate_path
from animation_effects import (
    matrix_effect_pycharm, 
    decrypt_effect_pycharm, 
    success_animation_pycharm, 
    failure_animation_pycharm,
    print_separator
)
from gui_setup import create_gui

# Resume data
RESUME_DATA = {
    "name": "Abdulla Syed",
    "contact": "9398254955 | abdulla_syed@srmap.edu.in | linkedin.com/in/abdulla-syed890g | github.com/AbdullaSD631",
    "summary": "Embedded Systems & IoT Developer with hands-on experience in firmware design, cloud integration, and microcontroller-based systems. Proven ability to design efficient, real-time embedded solutions using C, RTOS, and sensor interfaces. Strong background in wireless protocols and AWS-based IoT applications, with a focus on practical implementation and end-to-end deployment.",
    "skills": [
        "Languages: C, Python",
        "Embedded Platforms: PIC18F, ARM Cortex-M, ESP32",
        "Cloud & IoT: AWS IoT Core, Lambda, SNS, MQTT",
        "Development Tools: Arduino IDE, Linux, Git, Xilinx Vivado",
        "RTOS & Firmware: FreeRTOS, Keil µVision, MPLAB X",
        "Communication Protocols: I2C, SPI, UART, CAN, BLE, LoRa"
    ],
    "projects": [
        "Towards Secure IoT: A Lightweight PUF-Based Proximity-Aware Authentication Protocol for Resource-Constrained IoT Devices\n• Designed and implemented a proximity-aware authentication protocol using Physically Unclonable Functions (PUFs), tailored for ultra-low-power IoT devices.\n• Conducted protocol testing on Nexys A7 and ChipWhisperer boards, achieving 90% attack detection rate.\n• Improved resistance to power analysis attacks by 60% through optimized security parameter tuning and side-channel analysis techniques.",
    ],
    "linkedin_url": "https://www.linkedin.com/in/abdulla-syed890g"
}

IMAGE_PATH = "assets/abdulla_profile.jpg"
DECRYPTION_KEY = "iotsecurity"

def run_demo():
    """Runs the IoT expertise demo with PyCharm-compatible animations."""
    try:
        print("Initializing Secure IoT Vault...")
        time.sleep(1)
        
        # Show matrix effect
        matrix_effect_pycharm(duration=2)
        
        # Show encrypted path
        encrypted_path = obfuscate_path(IMAGE_PATH)
        print(f"Encrypted Data Access: {encrypted_path}")
        time.sleep(1.5)

        # Get decryption key
        print("\nEnter decryption key to unlock profile:")
        user_key = input("> ").strip().lower()

        if user_key == DECRYPTION_KEY:
            print("\nAuthentication successful! Decrypting profile...")
            time.sleep(1)
            
            # Show decryption effect
            decrypt_effect_pycharm(encrypted_path, IMAGE_PATH)
            time.sleep(1)
            
            # Show success animation
            success_animation_pycharm()
            time.sleep(1)
            
            # Display profile data
            print_separator()
            print("ABDULLA SYED - IOT EXPERTISE PROFILE")
            print_separator()
            print(f"Name: {RESUME_DATA['name']}")
            print(f"Contact: {RESUME_DATA['contact']}")
            print(f"Summary: {RESUME_DATA['summary']}")
            print("\nSkills:")
            for skill in RESUME_DATA["skills"]:
                print(f"  • {skill}")
            
            print("\nFeatured Project:")
            print(RESUME_DATA["projects"][0])
            
            time.sleep(2)
            
            # Launch GUI
            print("\nLaunching GUI Profile Showcase...")
            time.sleep(1)
            gui_window = create_gui(RESUME_DATA, IMAGE_PATH)
            if gui_window:
                gui_window.mainloop()
        else:
            failure_animation_pycharm()
            time.sleep(2)

        print(f"\nConnect with me: {RESUME_DATA['linkedin_url']}")
        print("Thank you for viewing my IoT expertise demo!")
        time.sleep(2)

    except Exception as e:
        print(f"Demo error: {e}")
        print("Please ensure all dependencies are installed:")
        print("pip install -r requirements.txt")

if __name__ == "__main__":
    start_time = time.time()
    run_demo()
    end_time = time.time()
    print(f"Demo completed in {end_time - start_time:.2f} seconds")