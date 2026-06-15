from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import TextRequest, TextResponse, ImageRequest, ImageResponse, VideoRequest, VideoResponse
from generators.text_gen import generate_text
from generators.image_gen import generate_image
from generators.video_gen import generate_video

app = FastAPI(title="Fabrika AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/generate/text", response_model=TextResponse)
async def api_generate_text(req: TextRequest):
    content = await generate_text(req.prompt, req.content_type, req.tone, req.language)
    return TextResponse(content=content, model="DeepSeek")

@app.post("/generate/image", response_model=ImageResponse)
async def api_generate_image(req: ImageRequest):
    url = await generate_image(req.prompt, req.style, req.size)
    return ImageResponse(image_url=url, model="placeholder")

@app.post("/generate/video", response_model=VideoResponse)
async def api_generate_video(req: VideoRequest):
    url = await generate_video(req.script, req.duration, req.style)
    return VideoResponse(video_url=url, model="placeholder")

@app.get("/health")
async def health():
    return {"status": "ok"}