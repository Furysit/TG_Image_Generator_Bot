from sd_pipeline import StableDiffusion
from helsinki_pipeline import Helsinki
from io import BytesIO
import logging

logger = logging.getLogger(__name__)

sd = StableDiffusion()
helsinki = Helsinki()

RUSSIAN_LETTERS = {
    'А', 'Б', 'В', 'Г', 'Д', 'Е', 'Ё', 'Ж', 'З', 'И', 'Й', 'К', 'Л', 'М',
    'Н', 'О', 'П', 'Р', 'С', 'Т', 'У', 'Ф', 'Х', 'Ц', 'Ч', 'Ш', 'Щ', 'Ъ',
    'Ы', 'Ь', 'Э', 'Ю', 'Я',
    'а', 'б', 'в', 'г', 'д', 'е', 'ё', 'ж', 'з', 'и', 'й', 'к', 'л', 'м',
    'н', 'о', 'п', 'р', 'с', 'т', 'у', 'ф', 'х', 'ц', 'ч', 'ш', 'щ', 'ъ',
    'ы', 'ь', 'э', 'ю', 'я'
}

def generate_image(prompt: str) -> bytes:
    logger.info(f"generate_image called with prompt: {prompt}")
    try:
        if RUSSIAN_LETTERS & set(prompt):
            logger.info("Russian letters detected → translating")
            translated = helsinki.translate(text=prompt)
            if translated:
                prompt = translated[0]['translation_text']
                logger.info(f"Translated to: {prompt}")
        
        logger.info("Starting image generation")
        image = sd.generate(prompt)
        logger.info("Image generated successfully")
        
        buffer = BytesIO()
        image.save(buffer, format="PNG")
        return buffer.getvalue()
    except Exception as e:
        logger.exception("Error in generate_image")
        raise