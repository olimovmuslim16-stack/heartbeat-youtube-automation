import json
import os
import sys
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python scripts/upload_youtube.py <video_path> <metadata.json>")
        return 2

    video_path = Path(sys.argv[1])
    metadata_path = Path(sys.argv[2])
    if not video_path.is_file():
        raise FileNotFoundError(f"Video not found: {video_path}")
    if not metadata_path.is_file():
        raise FileNotFoundError(f"Metadata not found: {metadata_path}")

    required_env = ["YOUTUBE_CLIENT_ID", "YOUTUBE_CLIENT_SECRET", "YOUTUBE_REFRESH_TOKEN"]
    missing = [key for key in required_env if not os.environ.get(key)]
    if missing:
        raise RuntimeError("Missing GitHub Actions secrets: " + ", ".join(missing))

    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    for key in ("title", "description", "tags", "categoryId", "privacyStatus", "madeForKids"):
        if key not in metadata:
            raise ValueError(f"Metadata is missing required field: {key}")

    if metadata["privacyStatus"] not in ("private", "unlisted", "public"):
        raise ValueError("privacyStatus must be private, unlisted, or public")
    if not isinstance(metadata["tags"], list):
        raise ValueError("tags must be a JSON array")
    if not isinstance(metadata["madeForKids"], bool):
        raise ValueError("madeForKids must be true or false")

    credentials = Credentials(
        token=None,
        refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"],
        token_uri="https://oauth2.googleapis.com/token",
        client_id=os.environ["YOUTUBE_CLIENT_ID"],
        client_secret=os.environ["YOUTUBE_CLIENT_SECRET"],
        scopes=SCOPES,
    )
    youtube = build("youtube", "v3", credentials=credentials)
    body = {
        "snippet": {
            "title": metadata["title"],
            "description": metadata["description"],
            "tags": metadata["tags"],
            "categoryId": str(metadata["categoryId"]),
        },
        "status": {
            "privacyStatus": metadata["privacyStatus"],
            "selfDeclaredMadeForKids": metadata["madeForKids"],
        },
    }
    media = MediaFileUpload(str(video_path), chunksize=-1, resumable=True)
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
    response = None
    while response is None:
        _, response = request.next_chunk()
    print("Upload complete. Video ID:", response["id"])
    print("Video URL: https://www.youtube.com/watch?v=" + response["id"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
