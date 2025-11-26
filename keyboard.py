from telegram import ReplyKeyboardMarkup

reply_keyboard = [
    ["/help", "/start"],
    ["/status", "/reset"]
]

markup = ReplyKeyboardMarkup(reply_keyboard, one_time_keyboard=False)
