from fastapi import APIRouter
from pydantic import BaseModel
from app.services.openai_service import generate_pet_tryon_image

router= APIRouter()

class GenerateRequest(BaseModel):
    petImageURL: str
    clothImageURL: str

@router.post("/generate")
async def generate_image(data: GenerateRequest):
    image_url= generate_pet_tryon_image(data.petImageURL, data.clothImageURL)
    return{"generatedImageURL": image_url}