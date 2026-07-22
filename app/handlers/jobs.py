from aiogram import Router, F
from aiogram.types import Message

router = Router()


@router.message(F.text == "💼 Government Jobs")
async def government_jobs(message: Message):

    await message.answer(
        """
🇮🇳 Government Jobs

1️⃣ SSC CGL 2026
💰 Salary: ₹44,900 - ₹1,42,400

2️⃣ UPSI Recruitment
💰 Salary: ₹35,400 - ₹1,12,400

3️⃣ Railway NTPC
💰 Salary: ₹29,200 - ₹92,300

More jobs coming soon...
"""
    )


@router.message(F.text == "🌍 Remote Jobs")
async def remote_jobs(message: Message):

    await message.answer(
        """
🌍 Remote Jobs

Send your skill.

Example:

Python Developer

React Developer

Java Developer

Data Analyst

UI UX Designer
"""
    )


@router.message(F.text)
async def search_jobs(message: Message):

    skill = message.text.lower()

    if "python" in skill:

        await message.answer(
            """
🐍 Python Developer Jobs

1️⃣ Python Backend Developer
📍 Remote
💰 ₹8-12 LPA

2️⃣ Django Developer
📍 Bangalore
💰 ₹10 LPA

3️⃣ Flask Developer
📍 Remote
💰 ₹7 LPA
"""
        )

    elif "react" in skill:

        await message.answer(
            """
⚛ React Developer Jobs

1️⃣ Frontend Developer
📍 Noida

2️⃣ React Engineer
📍 Remote
"""
        )

    else:

        await message.answer(
            "❌ No jobs found."
        )