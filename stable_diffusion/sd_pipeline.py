import torch
from PIL import Image
from diffusers import DiffusionPipeline


class StableDiffusion():
    def __init__(self):
        self.pipe = DiffusionPipeline.from_pretrained("stable-diffusion-v1-5/stable-diffusion-v1-5", dtype=torch.bfloat16, device_map="cuda")

    def generate(self, prompt: str) -> Image.Image:
        return self.pipe(prompt).images[0]