import io
from aiogram import  Dispatcher, html, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, BufferedInputFile, ReplyKeyboardMarkup, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext
import asyncio
from rq.job import Job

from image import ImageState
from redis_queue import q
from keyboards import image_kb, cancel_kb

from logger import logger

from bot_helper import BotHelper

dp = Dispatcher()

@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    logger.info(f"user: {message.from_user.full_name} Send START command")
    await message.answer(f"Привет, {html.bold(message.from_user.full_name)}! \nКликни на 👉Image👈 чтобы перейти к созданию картинки.", reply_markup=image_kb)

@dp.message(Command("image"))
@dp.message(F.text == "Image 🖼️")
async def command_image_handler(message : Message, state: FSMContext) -> None:
    logger.info(f"user: {message.from_user.full_name} Send IMAGE command")
    await message.answer(f"Отправь мне промпт для картинки \nПример : a photo of an astronaut riding a horse on mars [RU/EN]", reply_markup=cancel_kb)
    logger.info(f"setting state to waiting prompt")
    await state.set_state(ImageState.waiting_prompt)

@dp.message(ImageState.waiting_prompt, F.text.not_in({"Cancel ❌", "Отмена", "/cancel"}))
async def image_prompt_handler(message: Message, state: FSMContext):
    prompt = message.text
    logger.info(f"user: {message.from_user.full_name} Send prompt - {prompt}")
    await message.answer(f"генерирую изображение по промпту - {prompt} \nЭто может занять 1-2 минуты. Отправлю тебе как будет готово.", reply_markup=image_kb)
    logger.info(f"Sending prompt to queue")
    job = q.enqueue(
        "tasks.generate_image",
        prompt,
        job_timeout=600
    )
    logger.info(f"setting state to processing image")
    await state.set_state(ImageState.processing_image)
    await state.update_data(job_id=job.id)
    asyncio.create_task(monitor_job_status(message.chat.id, job.id, state))


@dp.message(F.text.in_({"Cancel ❌", "Отмена", "/cancel"}))
async def cancel_anywhere(message: Message, state: FSMContext):
    current_state = await state.get_state()
    if current_state is None:
        await message.answer("Нечего отменять 😊", reply_markup=image_kb)
        return
    
    logger.info(f"Отмена от {message.from_user.full_name} в состоянии {current_state}")
    await state.clear()
    await message.answer("Генерация отменена", reply_markup=image_kb)

async def monitor_job_status(chat_id: int, job_id: str, state: FSMContext):
    """Фоновая задача: проверяет статус каждые 10 секунд и отправляет результат"""
    
    bot = BotHelper.get_bot()

    while True:
        try:
            job = Job.fetch(job_id, connection=q.connection)

            if job.is_finished:
                image_bytes = job.result
                if isinstance(image_bytes, bytes):
                    await bot.send_photo(
                        chat_id=chat_id,
                        photo=BufferedInputFile(file=image_bytes, filename="image.png"),
                        caption="Готово! Вот твоё изображение 🎉"
                    )
                else:
                    await bot.send_message(chat_id, "Ошибка: результат не является изображением 😔")
                
                await state.clear()
                break

            elif job.is_failed:
                await bot.send_message(
                    chat_id,
                    "Генерация завершилась с ошибкой. Попробуйте другой промпт или позже."
                )
                await state.clear()
                break

            await asyncio.sleep(10)

        except Exception as e:
            logger.exception("Ошибка в monitor_job_status")
            await bot.send_message(chat_id, "Произошла ошибка при проверке статуса. Попробуйте позже.")
            await state.clear()
            break