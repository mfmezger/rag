from fastapi import APIRouter, UploadFile


router = APIRouter()


@router.post("/upload")
async def upload_file(files: UploadFile):
    pass
