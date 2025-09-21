"""
GUI setup module for Abdulla Syed's IoT Expertise Demo
Handles all graphical user interface components
"""

import os
import tkinter as tk
from tkinter import Frame, Label, Text, END, Button
from PIL import Image, ImageTk
import webbrowser

def create_gui(resume_data, image_path):
    """Creates a Tkinter GUI to display profile picture and resume data."""
    try:
        window = tk.Tk()
        window.title("Abdulla Syed - IoT Expertise Unlocked")
        window.geometry("550x750")
        window.configure(bg='white')

        # Main frame
        main_frame = Frame(window, bg='white', padx=20, pady=20)
        main_frame.pack(fill='both', expand=True)

        # Profile picture
        try:
            if os.path.exists(image_path):
                img = Image.open(image_path)
                img = img.resize((150, 150), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                img_label = Label(main_frame, image=photo, bg='white')
                img_label.image = photo
                img_label.pack(pady=10)
            else:
                img_label = Label(main_frame, text="Profile Image", 
                                 bg='lightgray', fg='darkblue', 
                                 font=("Arial", 12, "bold"),
                                 width=20, height=8)
                img_label.pack(pady=10)
        except Exception as e:
            img_label = Label(main_frame, text="Image Load Error", 
                             bg='lightgray', fg='red',
                             width=20, height=8)
            img_label.pack(pady=10)

        # Name and contact
        name_label = Label(main_frame, text=resume_data["name"], 
                          font=("Arial", 16, "bold"), bg='white')
        name_label.pack(pady=5)

        contact_label = Label(main_frame, text=resume_data["contact"], 
                             font=("Arial", 10), bg='white', wraplength=450)
        contact_label.pack(pady=5)

        # Open to Work badge
        badge_label = Label(main_frame, text="Open to Work", 
                           foreground="green", font=("Arial", 12, "bold"),
                           bg='white')
        badge_label.pack(pady=5)

        # Summary
        summary_frame = Frame(main_frame, bg='white')
        summary_frame.pack(fill='x', pady=10)
        
        summary_title = Label(summary_frame, text="Professional Summary:", 
                             font=("Arial", 12, "bold"), bg='white')
        summary_title.pack(anchor='w')
        
        summary_text = Text(summary_frame, height=4, width=60, 
                           wrap='word', font=("Arial", 10),
                           bg='#f0f0f0', relief='flat')
        summary_text.insert(END, resume_data["summary"])
        summary_text.config(state='disabled')
        summary_text.pack(fill='x', pady=5)

        # Skills
        skills_frame = Frame(main_frame, bg='white')
        skills_frame.pack(fill='both', expand=True, pady=10)
        
        skills_title = Label(skills_frame, text="Technical Skills:", 
                            font=("Arial", 12, "bold"), bg='white')
        skills_title.pack(anchor='w')
        
        skills_text = Text(skills_frame, height=6, width=60, 
                          wrap='word', font=("Arial", 10),
                          bg='#f0f0f0', relief='flat')
        for skill in resume_data["skills"]:
            skills_text.insert(END, f"• {skill}\n")
        skills_text.config(state='disabled')
        skills_text.pack(fill='both', expand=True, pady=5)

        # LinkedIn button
        def open_linkedin():
            webbrowser.open(resume_data['linkedin_url'])
            
        linkedin_btn = Button(main_frame, text="Connect on LinkedIn", 
                             command=open_linkedin, bg='#0077B5', fg='white',
                             font=("Arial", 12, "bold"), padx=20, pady=10)
        linkedin_btn.pack(pady=10)

        return window
        
    except Exception as e:
        print(f"GUI Error: {e}")
        # Fallback to terminal display
        print("\n" + "="*50)
        print("ABDULLA SYED - PROFILE")
        print("="*50)
        print(f"Name: {resume_data['name']}")
        print(f"Contact: {resume_data['contact']}")
        print(f"Summary: {resume_data['summary']}")
        print("\nSkills:")
        for skill in resume_data["skills"]:
            print(f"  • {skill}")
        print("\nConnect with me:", resume_data['linkedin_url'])
        return None