import os

from aiogram import Router, F
from aiogram.types import Message, PreCheckoutQuery
from aiogram.filters import Command

from dotenv import load_dotenv

load_dotenv()
payment = Router()

# TD: Дописать хендлер
@payment.message(Command("buy"))
async def invoice(message: Message):
    await message.answer_invoice(
        title="Премиум подписка",
        description="Доступ к ограниченным функциям",
        payload="ключ gta5",
        provider_token=os.getenv("PAYMENT_TOKEN"),
        currency="RUB",
        prices=[{"label": "Premium Access", "amount": 10000}], # type: ignore
    )

# FIX: Исправить баг
@payment.pre_checkout_query()
async def pre_checkout_query_hand(query: PreCheckoutQuery):
    user_id = query.from_user.id
    product = query.invoice_payload
    if product.replace("ключ", "").strip() in ["gta5", "cs2", "warface", "..."]:
        await query.answer(ok=True)


@payment.message(F.successful_payment)
async def success_payment(message: Message):  # FIX: Исправить баг
    await message.answer("Благодарим за покупку!")
    await message.answer("Ваш Steam-ключ: fjahfjhfjd478q937489324fhga981gfhdgfhds")
