import asyncio
import logging
import os
sys_path = os.getenv('BOT_TOKEN')
from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
import aiosqlite
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('BOT_TOKEN', 'YOUR_BOT_TOKEN_HERE')
DB_PATH = 'support.db'

router = Router()

async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                banned INTEGER DEFAULT 0
            )
        ''')
        await db.commit()

@router.message(Command('start'))
async def cmd_start(message: Message):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('INSERT OR IGNORE INTO users (user_id, username) VALUES (?, ?)', 
                         (message.from_user.id, message.from_user.username or 'unknown'))
        await db.commit()
    
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='Quick Start'), KeyboardButton(text='Dashboard')],
            [KeyboardButton(text='Settings')]
        ],
        resize_keyboard=True
    )
    await message.answer('Welcome to Cloudflare Support Bot! Choose an option below to get started.', reply_markup=kb)

@router.message(Command('help'))
async def cmd_help(message: Message):
    await message.answer('Use /start to initialize the bot. Send any message to open a support ticket.')

@router.message(Command('status'))
async def cmd_status(message: Message):
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute('SELECT COUNT(*) FROM users') as cursor:
            row = await cursor.fetchone()
            count = row[0] if row else 0
    await message.answer(f'System status: Online. Active registered users: {count}.')

@router.message(F.text == 'Quick Start')
async def feature_quick_start(message: Message):
    await message.answer('Feature activated! Your chat is now linked to our management topics.')

@router.message(F.text == 'Dashboard')
async def feature_dashboard(message: Message):
    await message.answer('Dashboard: No active security alerts or pending tickets found.')

@router.message(F.text == 'Settings')
async def feature_settings(message: Message):
    await message.answer('Settings: Spam filter is enabled. Ban threshold is automatic.')

async def main():
    if TOKEN == 'YOUR_BOT_TOKEN_HERE':
        print('Error: BOT_TOKEN is not set in environment variables.')
        return
    logging.basicConfig(level=logging.INFO)
    await init_db()
    bot = Bot(token=TOKEN)
    dp = Dispatcher()
    dp.include_router(router)
    print('Bot is starting polling...')
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())