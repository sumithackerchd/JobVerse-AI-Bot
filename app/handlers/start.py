from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from app.states.registration import Registration
from app.keyboards.register_keyboard import (
    state_keyboard,
    qualification_keyboard,
)
from app.keyboards.main_menu import main_menu

router = Router()


@router.message(CommandStart())
async def start(message: Message, state: FSMContext):

    await state.clear()

    await message.answer(
        "👋 Welcome to <b>JobVerse AI</b>\n\n"
        "Let's create your profile.\n\n"
        "📝 What is your full name?"
    )

    await state.set_state(Registration.name)


@router.message(Registration.name)
async def get_name(message: Message, state: FSMContext):

    await state.update_data(name=message.text)

    await message.answer(
        "🌍 Select your State",
        reply_markup=state_keyboard
    )

    await state.set_state(Registration.state)


@router.message(Registration.state)
async def get_state(message: Message, state: FSMContext):

    await state.update_data(state=message.text)

    await message.answer(
        "🎓 Select your Qualification",
        reply_markup=qualification_keyboard
    )

    await state.set_state(Registration.qualification)


@router.message(Registration.qualification)
async def finish_registration(message: Message, state: FSMContext):

    await state.update_data(qualification=message.text)

    user = await state.get_data()

    text = f"""
✅ <b>Registration Completed</b>

👤 Name : {user['name']}

🌍 State : {user['state']}

🎓 Qualification : {user['qualification']}

🎉 Welcome to JobVerse AI.
"""

    await message.answer(
        text,
        reply_markup=main_menu
    )

    await state.clear()