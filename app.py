
import tkinter as tk
from tkinter import messagebox
import requests
import smtplib
import os
from email.message import EmailMessage
from dotenv import load_dotenv

# Load Gmail credentials
load_dotenv()

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")

API_URL = (
    "https://api.coingecko.com/api/v3/simple/price"
    "?ids=bitcoin&vs_currencies=usd,inr"
)

REFRESH_INTERVAL = 60000
alert_sent = False
alert_settings = None


def send_email(price, target, condition):
    if not all([SENDER_EMAIL, SENDER_PASSWORD, RECEIVER_EMAIL]):
        raise ValueError("Please check your .env email settings.")

    email = EmailMessage()
    email["Subject"] = "Bitcoin Price Alert!"
    email["From"] = SENDER_EMAIL
    email["To"] = RECEIVER_EMAIL

    email.set_content(
        f"""Bitcoin Price Alert!

Current Bitcoin price: ${price:,.2f} USD

Your target price: ${target:,.2f} USD

Condition: {condition}

Your Bitcoin Price Notification app detected
that your target condition has been reached.
"""
    )

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(email)


def check_target(price):
    global alert_sent, alert_settings

    try:
        target = float(target_entry.get())
    except ValueError:
        return

    condition = condition_var.get()
    current_settings = (target, condition)

    if current_settings != alert_settings:
        alert_settings = current_settings
        alert_sent = False

    reached = (
        price >= target
        if condition == "Above or equal"
        else price <= target
    )

    if reached and not alert_sent:
        try:
            send_email(price, target, condition)
            alert_sent = True
            status_label.config(
                text="Target reached! Email sent successfully.",
                fg="#4ade80"
            )
        except Exception as error:
            status_label.config(
                text=f"Email error: {error}",
                fg="#f87171"
            )


def get_bitcoin_price():
    try:
        response = requests.get(API_URL, timeout=15)
        response.raise_for_status()

        data = response.json()["bitcoin"]

        usd_price = float(data["usd"])
        inr_price = float(data["inr"])

        usd_label.config(text=f"${usd_price:,.2f} USD")
        inr_label.config(text=f"₹{inr_price:,.2f} INR")

        status_label.config(
            text="Bitcoin price updated successfully.",
            fg="#4ade80"
        )

        check_target(usd_price)

    except requests.exceptions.RequestException:
        status_label.config(
            text="Internet/API connection failed.",
            fg="#f87171"
        )

    except (KeyError, ValueError, TypeError) as error:
        status_label.config(
            text=f"Price error: {error}",
            fg="#f87171"
        )


def automatic_refresh():
    get_bitcoin_price()
    root.after(REFRESH_INTERVAL, automatic_refresh)


def manual_refresh():
    get_bitcoin_price()


# Main window
root = tk.Tk()
root.title("Bitcoin Price Notification")
root.geometry("480x510")
root.resizable(False, False)
root.configure(bg="#172554")

heading = tk.Label(
    root,
    text="₿ Bitcoin Price Tracker",
    font=("Arial", 21, "bold"),
    bg="#172554",
    fg="white"
)
heading.pack(pady=20)

usd_title = tk.Label(
    root,
    text="Bitcoin Price in USD",
    font=("Arial", 12),
    bg="#172554",
    fg="#cbd5e1"
)
usd_title.pack()

usd_label = tk.Label(
    root,
    text="Loading...",
    font=("Arial", 20, "bold"),
    bg="#172554",
    fg="#facc15"
)
usd_label.pack(pady=5)

inr_title = tk.Label(
    root,
    text="Bitcoin Price in INR",
    font=("Arial", 12),
    bg="#172554",
    fg="#cbd5e1"
)
inr_title.pack()

inr_label = tk.Label(
    root,
    text="Loading...",
    font=("Arial", 20, "bold"),
    bg="#172554",
    fg="#4ade80"
)
inr_label.pack(pady=5)

refresh_button = tk.Button(
    root,
    text="Refresh Bitcoin Price",
    font=("Arial", 11, "bold"),
    bg="#2563eb",
    fg="white",
    command=manual_refresh,
    padx=12,
    pady=6
)
refresh_button.pack(pady=12)

# Target price section
target_title = tk.Label(
    root,
    text="Set Your Bitcoin Alert (USD)",
    font=("Arial", 12, "bold"),
    bg="#172554",
    fg="white"
)
target_title.pack(pady=5)

target_entry = tk.Entry(
    root,
    font=("Arial", 12),
    justify="center"
)
target_entry.pack(pady=5)

condition_var = tk.StringVar(value="Above or equal")

condition_menu = tk.OptionMenu(
    root,
    condition_var,
    "Above or equal",
    "Below or equal"
)
condition_menu.config(
    font=("Arial", 10),
    bg="#dbeafe"
)
condition_menu.pack(pady=5)

status_label = tk.Label(
    root,
    text="Connecting to API...",
    font=("Arial", 9),
    bg="#172554",
    fg="white",
    wraplength=420
)
status_label.pack(pady=12)

# Start app
root.after(500, automatic_refresh)

root.mainloop()
