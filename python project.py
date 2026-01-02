import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta
import random

exam_running = False
end_time = None

# START EXAM FUNCTION
def start_exam():
    global exam_running, end_time
    if exam_running:
        messagebox.showinfo("Info", "Exam is already running!")
        return
    
    messagebox.showinfo("Exam Started", "Your online exam has started!")
    
    exam_running = True
    # Set exam duration (2 minutes for demo)
    exam_duration = timedelta(minutes=2)
    end_time = datetime.now() + exam_duration
    update_timer()
    log_activity("Exam Started")

# TIMER
def update_timer():
    global exam_running
    if exam_running:
        remaining = end_time - datetime.now()
        if remaining.total_seconds() <= 0:
            timer_label.config(text="Time Left: 00:00")
            messagebox.showinfo("Time Over", "Your exam time is over!")
            exam_running = False
            log_activity("Exam Ended (Time Over)")
        else:
            minutes, seconds = divmod(int(remaining.total_seconds()), 60)
            timer_label.config(text=f"Time Left: {minutes:02d}:{seconds:02d}")
            root.after(1000, update_timer)
            
            # Simulated cheating detection (randomly alert)
            if random.randint(1, 50) == 25:  # ~2% chance every second
                alert_cheating()

# JAB KOY CHEATER CHEATING KRE TO OSKO DETECT KRTA HAI YE FUNCTION
def alert_cheating():
    messagebox.showwarning("Cheating Detected!", "A possible cheating attempt detected!")
    log_activity("Cheating Alert")

# ACTIVATION KA FUNCTION
def log_activity(activity):
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("exam_log.txt", "a") as file:
        file.write(f"{current_time} - {activity}\n")

# EXIT FUNCTION 
def exit_exam():
    global exam_running
    if exam_running:
        log_activity("Exam Ended (User Exit)")
    root.destroy()

# GUI
root = tk.Tk()
root.title("Online Exam Proctoring System")
root.geometry("600x400")
root.resizable(False, False)

title_label = tk.Label(root, text="Welcome to Online Exam Proctoring", font=("Arial", 18, "bold"))
title_label.pack(pady=20)

instr_text = "1. Click 'Start Exam' to begin.\n2. Timer will run automatically.\n3. Your activities will be logged.\n4. System may alert for cheating."
instr_label = tk.Label(root, text=instr_text, font=("Arial", 14))
instr_label.pack(pady=10)

timer_label = tk.Label(root, text="Time Left: --:--", font=("Arial", 16), fg="blue")
timer_label.pack(pady=20)

start_btn = tk.Button(root, text="Start Exam", command=start_exam, bg="green", fg="white", font=("Arial", 14))
start_btn.pack(pady=10)

exit_btn = tk.Button(root, text="Exit", command=exit_exam, bg="red", fg="white", font=("Arial", 14))
exit_btn.pack(pady=10)

root.mainloop()
