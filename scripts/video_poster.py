"""Make a guide video's preview picture, and print its length for the guide.

    python scripts/video_poster.py "video.mp4" YOUTUBE_ID [second to show, default 3]

Needs opencv-python (not in requirements.txt: only used on the laptop).
"""
import sys
from pathlib import Path

import cv2

path, video_id = sys.argv[1:3]
second = float(sys.argv[3]) if len(sys.argv) > 3 else 3
video = cv2.VideoCapture(path)
length = video.get(cv2.CAP_PROP_FRAME_COUNT) / video.get(cv2.CAP_PROP_FPS)
video.set(cv2.CAP_PROP_POS_MSEC, second * 1000)
ok, frame = video.read()
if not ok:
    sys.exit(f"No picture at {second} seconds")
out = Path(__file__).parent.parent / "assets" / "images" / f"video-{video_id}.jpg"
picture = cv2.resize(frame, (540, 960), interpolation=cv2.INTER_AREA)
out.write_bytes(cv2.imencode(".jpg", picture, [cv2.IMWRITE_JPEG_QUALITY, 80])[1].tobytes())
print(f"{out}\nseconds: {int(length)}")
