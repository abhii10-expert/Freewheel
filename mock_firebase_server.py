from fastapi import FastAPI, UploadFile, File, HTTPException
import uvicorn

app = FastAPI(title="Pacepal Async Creative Ingestion Mock")

@app.post("/rest/v2/creative-assets")
async def register_asset(payload: dict):
    """
    Step 1: Register creative asset metadata
    """
    if not payload.get("advertiser_id") or not payload.get("creative_asset_name"):
        raise HTTPException(status_code=400, detail="Missing required metadata")
        
    # Return mock NOT_SUBMITTED (0) state
    return {
        "id": 4096,
        "name": payload["creative_asset_name"],
        "video_status": 0,
        "message": "Asset metadata registered. Awaiting binary upload."
    }

@app.post("/rest/v2/creative-assets/upload/{asset_id}")
async def upload_asset(asset_id: int, file: UploadFile = File(...)):
    """
    Step 2: Binary file upload
    """
    if not file.filename.endswith(".mp4"):
        raise HTTPException(status_code=400, detail="Only MP4 videos supported")
        
    return {
        "id": asset_id,
        "filename": file.filename,
        "video_status": 1, # PENDING
        "message": "Binary uploaded successfully. Asynchronous transcoding initiated."
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
