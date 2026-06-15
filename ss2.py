from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date


raw_files = [
    {
        "filename": "pod_ep1.mp3",
        "size_bytes": 4500,
        "duration_sec": 180,
        "upload_at": "2026-06-10"
    },
    {
        "filename": "movie_trailer.mp4",
        "size_bytes": 105000,
        "duration_sec": 145,
        "upload_at": "2026-06-31"
    },
    {
        "filename": "clip_short.mp4",
        "size_bytes": 8200,
        "duration_sec": 15,
        "upload_at": "2026-05-15"
    }
]

safe_create_dir("media_vault")
for media_file in raw_files:

    filename = media_file["filename"]
    size_bytes = media_file["size_bytes"]
    duration_seconds = media_file["duration_sec"]
    upload_at = media_file["upload_at"]

    disk_blocks = calculate_disk_blocks(size_bytes)

    upload_date = parse_and_inspect_date(upload_at)

    if filename.endswith(".mp4"):
        media_type = "VIDEO"
    elif filename.endswith(".mp3"):
        media_type = "AUDIO"
    else:
        media_type = "UNKNOWN"
    print(f"\nFile Name       : {filename}")
    print(f"Media Type      : {media_type}")
    print(f"Size (Bytes)    : {size_bytes}")
    print(f"Duration (Sec)  : {duration_seconds}")
    print(f"Disk Blocks     : {disk_blocks}")

    if upload_date:
        print(f"Upload Date: {upload_date.date()}")
    else:
        print("Upload Date: INVALID")