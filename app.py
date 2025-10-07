from fastapi import FastAPI, File, Form, UploadFile
from fastapi.responses import JSONResponse
import requests

app = FastAPI()

@app.post("/upload")
async def upload_image(
    file: UploadFile = File(...),
    title: str = Form("My Test Image")
):
    url = "https://api.imghippo.com/v1/upload"
    files = {"file": (file.filename, file.file, file.content_type)}
    data = {
        "api_key": "b337e77ab7b8b07f82fc91e88ec99ba7",
        "title": title
    }
    headers = {
        # Pretend to be a browser to reduce Cloudflare blocking
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                      "AppleWebKit/605.1.15 (KHTML, like Gecko) "
                      "Version/18.5 Safari/605.1.15",
        "Accept": "*/*"
    }

    try:
        r = requests.post(url, files=files, data=data, headers=headers)

        # Try parsing JSON; if it fails, return truncated HTML for inspection
        try:
            return JSONResponse(content=r.json(), status_code=r.status_code)
        except ValueError:
            return JSONResponse(
                content={"html_response": r.text[:500]},  # first 500 chars of HTML
                status_code=r.status_code
            )

    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)
