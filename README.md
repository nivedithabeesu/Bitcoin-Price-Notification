
# Bitcoin Price Notification System

A Python-based desktop application that tracks live Bitcoin prices and sends automatic email alerts when a specified target price is reached.

## Features
- Live Bitcoin price tracking
- Displays prices in USD and INR
- Manual price refresh
- Custom target price alerts
- Automatic Gmail notifications
- User-friendly Tkinter interface

## Technologies Used
- Python
- Tkinter
- Requests API
- CoinGecko API
- SMTP
- Gmail
- Python-dotenv

## Installation

1. Clone this repository.
2. Install dependencies:

   pip install requests python-dotenv

3. Create a `.env` file in the project folder.
4. Add your Gmail configuration:

   SENDER_EMAIL=your_email@gmail.com
   SENDER_PASSWORD=your_app_password
   RECEIVER_EMAIL=your_email@gmail.com

5. Run the application:

   python app.py

## Security
Never upload your `.env` file or Gmail App Password to GitHub.

## Author
Beesu Niveditha
