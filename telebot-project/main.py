import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from dotenv import load_dotenv

# Import our custom API functions
from exchange_api import get_rate_comparison

# Load environment variables
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("No BOT_TOKEN found in environment variables. Please set it in .env file.")

bot = telebot.TeleBot(BOT_TOKEN)

BASE_CURRENCY = "USD"
TARGET_CURRENCIES = ["EUR", "GBP", "JPY", "CAD", "AUD", "UAH"]

def generate_currency_keyboard():
    """Generates an inline keyboard with our target currencies."""
    keyboard = InlineKeyboardMarkup()
    buttons = []
    
    # Create a button for each target currency
    for curr in TARGET_CURRENCIES:
        btn = InlineKeyboardButton(text=f"🇺🇸 USD to {curr}", callback_data=f"rate_{curr}")
        buttons.append(btn)
        
    # Add buttons in rows of 2
    for i in range(0, len(buttons), 2):
        row = buttons[i:i+2]
        keyboard.row(*row)
        
    return keyboard

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        "👋 Welcome to the **Exchange Rate Bot**!\n\n"
        f"I can show you the current exchange rate for **{BASE_CURRENCY}** "
        "and compare it to the rate from 7 days ago.\n\n"
        "Please select a currency below to get started:"
    )
    bot.reply_to(
        message, 
        welcome_text, 
        reply_markup=generate_currency_keyboard(),
        parse_mode="Markdown"
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith('rate_'))
def callback_query(call):
    # Answer the callback to remove the "loading" state on the button
    bot.answer_callback_query(call.id, text="Fetching latest rates...")
    
    # Extract the target currency
    target_currency = call.data.split('_')[1]
    
    # Fetch data
    try:
        data = get_rate_comparison(BASE_CURRENCY, target_currency)
        
        if not data:
            bot.edit_message_text(
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                text="❌ Failed to fetch exchange rate data. Please try again later.",
                reply_markup=generate_currency_keyboard()
            )
            return
            
        current = data["current_rate"]
        past = data["past_rate"]
        sign = data["sign"]
        pct = data["diff_pct"]
        indicator = data["indicator"]
        days = data["days_ago"]
        
        # Format the response message
        msg_text = (
            f"💱 **{BASE_CURRENCY} / {target_currency}** Exchange Rate\n"
            f"━━━━━━━━━━━━━━━━━━━━\n"
            f"**Current:** `{current:.4f}`\n"
            f"**{days} Days Ago:** `{past:.4f}`\n"
            f"**Change:** {indicator} `{sign}{pct:.2f}%`\n\n"
            "Select another currency to check:"
        )
        
        # Edit the message with the new text but keep the keyboard
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=msg_text,
            reply_markup=generate_currency_keyboard(),
            parse_mode="Markdown"
        )
        
    except Exception as e:
        print(f"Error handling callback: {e}")
        bot.send_message(call.message.chat.id, "An error occurred while fetching the data.")

def main():
    print("Bot is starting... (Press Ctrl+C to stop)")
    # Start polling
    bot.infinity_polling()

if __name__ == "__main__":
    main()

