from pydantic import BaseModel

class TextRequest(BaseModel):
    prompt: str
    content_type: str = "article"
    tone: str = "professional"
    language: str = "ru"

class TextResponse(BaseModel):
    content: str
    model: str

class ImageRequest(BaseModel):
    prompt: str
    style: str = "photorealistic"
    size: str = "1024x1024"

class ImageResponse(BaseModel):
    image_url: str
    model: str

class VideoRequest(BaseModel):
    script: str
    duration: int = 15
    style: str = "realistic"

class VideoResponse(BaseModel):
    video_url: str
    model: str