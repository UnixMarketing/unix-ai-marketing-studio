import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext

# Create window
window = tk.Tk()
window.title("Unix AI Marketing Studio")
window.geometry("700x600")
window.configure(bg="#F5F7FA")
window.resizable(False, False)

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "TCombobox",
    fieldbackground="white",
    background="white",
    foreground="#1F2937",
    padding=5,
    font=("Arial", 11)
)

# Title
title = tk.Label(
    window,
    text="Unix AI Marketing Studio",
    font=("Arial", 20, "bold"),
    bg="#F5F7FA",
    fg="#1F2937"
)

title.pack(pady=20)

# Offer
tk.Label(
    window,
    text="Offer",
    bg="#F5F7FA",
    fg="#1F2937"
).pack(anchor="w", padx=20)

offer = ttk.Combobox(
    window,
    values=[
        "AI Business Mastery",
        "Faceless YouTube Acceleration Program"
    ]
)
offer.pack(fill="x", padx=20, pady=5)

# Topic
tk.Label(
    window,
    text="Topic",
    bg="#F5F7FA",
    fg="#1F2937"
).pack(anchor="w", padx=20)

topic = tk.Entry(
    window,
    font=("Arial", 11),
    relief="solid",
    bd=1
)
topic.pack(fill="x", padx=20, pady=5)

# Audience
tk.Label(
    window,
    text="Target Audience",
    bg="#F5F7FA",
    fg="#1F2937"
).pack(anchor="w", padx=20)

audience = tk.Entry(
    window,
    font=("Arial", 11),
    relief="solid",
    bd=1
)
audience.pack(fill="x", padx=20, pady=5)

# Marketing Goal
tk.Label(
    window,
    text="Marketing Goal",
    bg="#F5F7FA",
    fg="#1F2937"
).pack(anchor="w", padx=20)

goal = tk.Entry(
    window,
    font=("Arial", 11),
    relief="solid",
    bd=1
)
goal.pack(fill="x", padx=20, pady=5)
# Desired Emotion
tk.Label(
    window,
    text="Desired Emotion",
    bg="#F5F7FA",
    fg="#1F2937"
).pack(anchor="w", padx=20)

emotion = tk.Entry(
    window,
    font=("Arial", 11),
    relief="solid",
    bd=1
)
emotion.pack(fill="x", padx=20, pady=5)
# Post Length
tk.Label(
    window,
    text="Post Length",
    bg="#F5F7FA",
    fg="#1F2937"
).pack(anchor="w", padx=20)

length = ttk.Combobox(
    window,
    values=["Short", "Medium", "Long"],
    font=("Arial", 11),
    state="readonly"

)

length.pack(fill="x", padx=20, pady=5)
# Platforms
tk.Label(
    window,
    text="Platforms",
    bg="#F5F7FA",
    fg="#1F2937"
).pack(anchor="w", padx=20)

platforms = tk.Entry(
    window,
    font=("Arial", 11),
    relief="solid",
    bd=1
)

platforms.pack(fill="x", padx=20, pady=5)

# Generate Button
generate = tk.Button(
    window,
    text="🚀 Generate Content",
    font=("Arial", 12, "bold"),
    bg="#1D4ED8",
    fg="white",
    activebackground="#1E40AF",
    activeforeground="white",
    relief="flat",
    bd=0,
    padx=20,
    pady=10,
    cursor="hand2",
    command=lambda: (
    subprocess.run([
        "py",
        "main.py",
        offer.get(),
        topic.get(),
        audience.get(),
        goal.get(),
        emotion.get(),
        length.get(),
        platforms.get()
    ]),
    messagebox.showinfo(
    "Success",
    "Your marketing content has been generated successfully!"
    )
))
generate.pack(pady=25)

output_box = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    width=80,
    height=15,
    font=("Arial", 10)
)

output_box.pack(padx=20, pady=10)

window.mainloop()
