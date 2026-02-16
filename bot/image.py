from aiogram.fsm.state import State, StatesGroup

class ImageState(StatesGroup):
    waiting_prompt = State()
    processing_image = State()