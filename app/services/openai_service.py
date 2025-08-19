import openai
from app.config import OPENAI_API_KEY

openai.api_key= OPENAI_API_KEY

def generate_pet_tryon_image(pet_image_url, cloth_image_url):
    prompt= (
        f" A prompt for pet : {pet_image_url}"
        f" A prompt for cloth: {cloth_image_url}, perfectly fitted"
    )

    response= openai.images.generate(
        model="gpt-4o",
        prompt=prompt,
        size= "1024x1024"
    )