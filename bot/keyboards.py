from aiogram.utils.keyboard import ReplyKeyboardBuilder

cancel_builder = ReplyKeyboardBuilder()
cancel_builder.button(text="Cancel ❌")
cancel_builder.adjust(1)
cancel_kb = cancel_builder.as_markup(
    resize_keyboard=True,
    one_time_keyboard=True,
    input_field_placeholder="Write prompt or send /cancel"
)

image_builder = ReplyKeyboardBuilder()
image_builder.button(text="Image 🖼️")
image_builder.adjust(1)
image_kb = image_builder.as_markup(
    resize_keyboard=True,
    one_time_keyboard=False
)