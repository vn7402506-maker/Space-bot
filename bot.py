import os
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN", "")
ADMIN_CONTACT = os.getenv("ADMIN_CONTACT", "@your_admin")
PAYMENT_INFO = os.getenv("PAYMENT_INFO", "Уточните доступные способы оплаты у администратора.")
STORE_NAME = os.getenv("STORE_NAME", "SPACE+")

# Заполните каталог только законными товарами и услугами.
PRODUCTS = [
    {"name": "Товар 1", "description": "Описание товара", "price": "Уточняйте"},
    {"name": "Товар 2", "description": "Описание товара", "price": "Уточняйте"},
]

bot = Bot(token=TOKEN)
dp = Dispatcher()

def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛍 Каталог", callback_data="catalog")],
        [InlineKeyboardButton(text="💰 Прайс", callback_data="price")],
        [InlineKeyboardButton(text="💳 Оплата", callback_data="payment")],
        [InlineKeyboardButton(text="📞 Контакты", callback_data="contacts")],
        [InlineKeyboardButton(text="🆘 Поддержка", callback_data="support")],
    ])

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        f"Добро пожаловать в {STORE_NAME}!\n\n"
        "Выберите нужный раздел в меню ниже.",
        reply_markup=main_menu()
    )

@dp.callback_query(F.data == "catalog")
async def catalog(callback: CallbackQuery):
    lines = ["🛍 <b>Каталог</b>\n"]
    for item in PRODUCTS:
        lines.append(
            f"<b>{item['name']}</b>\n{item['description']}\nЦена: {item['price']}\n"
        )
    await callback.message.edit_text("\n".join(lines), reply_markup=main_menu(), parse_mode="HTML")
    await callback.answer()

@dp.callback_query(F.data == "price")
async def price(callback: CallbackQuery):
    lines = ["💰 <b>Прайс</b>\n"]
    for item in PRODUCTS:
        lines.append(f"• {item['name']} — {item['price']}")
    await callback.message.edit_text("\n".join(lines), reply_markup=main_menu(), parse_mode="HTML")
    await callback.answer()

@dp.callback_query(F.data == "payment")
async def payment(callback: CallbackQuery):
    await callback.message.edit_text(
        f"💳 <b>Оплата</b>\n\n{PAYMENT_INFO}",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "contacts")
async def contacts(callback: CallbackQuery):
    await callback.message.edit_text(
        f"📞 <b>Контакты</b>\n\nАдминистратор: {ADMIN_CONTACT}",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "support")
async def support(callback: CallbackQuery):
    await callback.message.edit_text(
        f"🆘 <b>Поддержка</b>\n\nНапишите администратору: {ADMIN_CONTACT}",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

async def main():
    if not TOKEN:
        raise RuntimeError("Укажите BOT_TOKEN в файле .env")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
