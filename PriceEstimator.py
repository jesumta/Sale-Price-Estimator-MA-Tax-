import tkinter as tk
from tkinter import messagebox

TAX_RATE = 0.0625  # 6.25%
prices = []

# ---------- Functions ----------
def add_price(event=None):
    try:
        price = float(entry_price.get())
        if price < 0:
            raise ValueError
        prices.append(price)
        entry_price.delete(0, tk.END)
        update_totals()
    except ValueError:
        messagebox.showerror("Error", "Ingresa un precio válido (número positivo).")

def update_totals():
    subtotal = sum(prices)
    tax = subtotal * TAX_RATE
    total = subtotal + tax
    label_subtotal_value.config(text=f"${subtotal:.2f}")
    label_tax_value.config(text=f"${tax:.2f}")
    label_total_value.config(text=f"${total:.2f}")

def reset():
    prices.clear()
    entry_price.delete(0, tk.END)
    update_totals()

def finish():
    root.destroy()

# ---------- Colors ----------
bg_color = "#121212"
text_color = "#E6E6E6"
accent = "#3A8DFF"
entry_bg = "#2A2A2A"
entry_fg = "#FFFFFF"
button_bg = "#F0F0F0"
button_hover = "#D9D9D9"
button_text = "#000000"
button_border = "#888888"

# ---------- UI Setup ----------
root = tk.Tk()
root.title("Price Estimator")
root.geometry("600x600")
root.configure(bg=bg_color)

def on_enter(e): e.widget["background"] = button_hover
def on_leave(e): e.widget["background"] = button_bg

# ---------- Main Container ----------
main_frame = tk.Frame(root, bg=bg_color)
main_frame.place(relx=0.5, rely=0.5, anchor="center")  # Perfect centering

# ---------- Title ----------
tk.Label(main_frame, text="Price Calculator (MA Tax)",
         font=("Helvetica", 30, "bold"), fg=accent, bg=bg_color).pack(pady=20)

# ---------- Entry ----------
frame_entry = tk.Frame(main_frame, bg=bg_color)
frame_entry.pack(pady=12)

tk.Label(frame_entry, text="Product Price ($):",
         fg=text_color, bg=bg_color, font=("Helvetica", 20)).grid(row=0, column=0, padx=10)

entry_price = tk.Entry(frame_entry, width=15, bg=entry_bg, fg=entry_fg,
                       insertbackground="white", justify="center",
                       relief="flat", highlightbackground=button_border,
                       highlightthickness=1, font=("Helvetica", 14))
entry_price.grid(row=0, column=1)
entry_price.bind("<Return>", add_price)

# ---------- Buttons ----------
frame_buttons = tk.Frame(main_frame, bg=bg_color)
frame_buttons.pack(pady=20)

for i, (text, cmd) in enumerate([
    ("Add Product", add_price),
    ("Reset Count", reset)
]):
    btn = tk.Button(frame_buttons, text=text, command=cmd, width=14,
                    bg=button_bg, fg=button_text,
                    activebackground=button_hover, activeforeground=button_text,
                    relief="flat", bd=1, highlightbackground=button_border,
                    font=("Helvetica", 13, "bold"), height=2)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    btn.grid(row=0, column=i, padx=12)

# ---------- Totals ----------
frame_totals = tk.Frame(main_frame, bg=bg_color)
frame_totals.pack(pady=20)

tk.Label(frame_totals, text="Subtotal:", fg=text_color, bg=bg_color,
         font=("Helvetica", 15)).grid(row=0, column=0, sticky="e", padx=10, pady=5)
label_subtotal_value = tk.Label(frame_totals, text="$0.00", fg=accent, bg=bg_color,
                                font=("Helvetica", 15, "bold"))
label_subtotal_value.grid(row=0, column=1, sticky="w")

tk.Label(frame_totals, text=f"Tax ({TAX_RATE*100:.2f}%):", fg=text_color, bg=bg_color,
         font=("Helvetica", 15)).grid(row=1, column=0, sticky="e", padx=10, pady=5)
label_tax_value = tk.Label(frame_totals, text="$0.00", fg=accent, bg=bg_color,
                           font=("Helvetica", 15, "bold"))
label_tax_value.grid(row=1, column=1, sticky="w")

tk.Label(frame_totals, text="Total:", fg=text_color, bg=bg_color,
         font=("Helvetica", 18, "bold")).grid(row=2, column=0, sticky="e", padx=10, pady=10)
label_total_value = tk.Label(frame_totals, text="$0.00", fg="#6EE7B7", bg=bg_color,
                             font=("Helvetica", 18, "bold"))
label_total_value.grid(row=2, column=1, sticky="w")

# ---------- Close button ----------
final_btn = tk.Button(main_frame, text="Close", command=finish,
                      fg="black",bg="black",font=("Helvetica", 15, "bold"), height=2)
final_btn.bind("<Enter>", on_enter)
final_btn.bind("<Leave>", on_leave)
final_btn.pack(pady=25)

update_totals()
root.mainloop()
