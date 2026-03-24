from fastapi import APIRouter, UploadFile, HTTPException
from fastapi.responses import StreamingResponse

from src.services.report_service import process_file

router = APIRouter()


@router.post("/public/report/export")
async def export_report(file: UploadFile):
    if not file.filename:
        raise HTTPException(status_code=400, detail="File is required")

    stream = await process_file(file)

    return StreamingResponse(
        stream,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=report.xlsx"},
    )