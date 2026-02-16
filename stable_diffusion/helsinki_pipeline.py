from transformers import pipeline


class Helsinki:
    def __init__(self): 
        self.pipe = pipeline("translation", model="Helsinki-NLP/opus-mt-ru-en")

    def translate(self, text):
        return self.pipe(text)