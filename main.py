import textwrap
import random
from tkinter import *

window = Tk()
window.title("Words Typing Timer")
window.minsize(width=600, height=800)
window.config(padx=20,pady=20)
window.update_idletasks()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)
window.geometry(f"+{x}+{y}")

input = None
current_paragraph = ""

topics = [
    "The importance of daily exercise for mental and physical health.",
    "How technology is reshaping the education system.",
    "The role of artificial intelligence in modern businesses.",
    "Climate change and the responsibilities of individuals.",
    "The psychological effects of social media on teenagers."
]

def generate_paragraph(topic):
    base_sentence = (
        f"{topic} This topic has become increasingly relevant in recent years, "
        f"as more research and observation reveal its impact on our lives. "
        f"It is essential to understand how it influences different aspects of our society, "
        f"including economic development, social interaction, and personal well-being. "
        f"Experts agree that taking a proactive approach can lead to significant improvements. "
        f"However, challenges remain in implementing widespread changes. "
        f"By raising awareness and encouraging informed action, we can begin to address these issues. "
        f"Education, policy reform, and community engagement all play critical roles. "
        f"As we move forward, collaboration and innovation will be key. "
        f"People from all walks of life must come together to create solutions that are both practical and sustainable."
    )
    expanded = " ".join([base_sentence] * 5)
    wrapped = " ".join(textwrap.wrap(expanded, width=1000))
    return " ".join(wrapped.split()[:200])

paragraphs = [generate_paragraph(topic) for topic in topics]

label = Label(text="Welcome to Words Typing Timer", font=("Arial",32))
label.grid(column=2,row=0)

label2 = Label(text="You will get a 60 seconds to type the text, and will find out your words per minute speed!", font=("Arial",18), wraplength=600)
label2.grid(column=2,row=1)

def calculator():
    global input, current_paragraph
    words = input.get("1.0", END).strip()
    number = len(words.split())
    print(words)
    if current_paragraph.startswith(words):
        return f"Your text were without mistakes congrats!\nYour speed is {number} words/min"
    else:
        return f"Your text had mistakes. Try again."

timer_label = Label(text="Time left: 60", font=("Arial", 18))
timer_label.grid(column=2, row=6)

def countdown(time_left):
    timer_label.config(text=f"Time left: {time_left}")
    if time_left > 0:
        window.after(1000, countdown, time_left - 1)
    else:
        timer_label.config(text=f"Time's up! {calculator()}")

def button_click():
    global input, current_paragraph
    current_paragraph = paragraphs[random.randint(0,4)]
    label3 = Label(text=current_paragraph, font=("Arial",12),wraplength=600)
    label3.grid(column=2,row=3)
    input = Text(height=10, width=80)
    input.grid(column=2,row=4)
    countdown(10)

button = Button(text="Start the timer",command=button_click)
button.grid(column=2,row=2)

window.mainloop()
