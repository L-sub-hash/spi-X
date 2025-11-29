import tkinter as tk
from tkinter import scrolledtext, messagebox
from core.dispatcher import dispatch_scan
from core.formatter import format_for_cli

def run_scan():
    user_input = entry.get()
    if not user_input:
        messagebox.showwarning("Input Required", "Please enter a target to scan.")
        return

    result = dispatch_scan(user_input)
    output = format_for_cli(result)
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, output)

# GUI setup
window = tk.Tk()
window.title("SPI-X OSINT Scanner")
window.geometry("600x500")

label = tk.Label(window, text="Enter email, IP, domain, or username:")
label.pack(pady=10)

entry = tk.Entry(window, width=50)
entry.pack(pady=5)

scan_button = tk.Button(window, text="Run Scan", command=run_scan)
scan_button.pack(pady=10)

output_box = scrolledtext.ScrolledText(window, width=70, height=20)
output_box.pack(pady=10)

window.mainloop()
