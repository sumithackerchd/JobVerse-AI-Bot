from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="💼 Government Jobs"),
            KeyboardButton(text="🏢 Private Jobs"),
        ],
        [
            KeyboardButton(text="🌍 Remote Jobs"),
            KeyboardButton(text="💻 Work From Home"),
        ],
        [
            KeyboardButton(text="🎓 Internships"),
            KeyboardButton(text="🌎 International Jobs"),
        ],
        [
            KeyboardButton(text="🔍 Search Jobs"),
            KeyboardButton(text="❤️ Saved Jobs"),
        ],
        [
            KeyboardButton(text="👤 My Profile"),
            KeyboardButton(text="🤖 AI Resume"),
        ],
        [
            KeyboardButton(text="⭐ Premium"),
            KeyboardButton(text="⚙ Settings"),
        ],
    ],
    resize_keyboard=True,
    input_field_placeholder="Select an option..."
)