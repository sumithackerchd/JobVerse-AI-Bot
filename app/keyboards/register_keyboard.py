from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

state_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Uttar Pradesh"),
            KeyboardButton(text="Delhi")
        ],
        [
            KeyboardButton(text="Haryana"),
            KeyboardButton(text="Punjab")
        ],
        [
            KeyboardButton(text="Rajasthan"),
            KeyboardButton(text="Other")
        ]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)

qualification_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="10th"),
            KeyboardButton(text="12th")
        ],
        [
            KeyboardButton(text="ITI"),
            KeyboardButton(text="Diploma")
        ],
        [
            KeyboardButton(text="Graduate"),
            KeyboardButton(text="Post Graduate")
        ]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)