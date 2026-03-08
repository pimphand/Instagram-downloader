#!/usr/bin/env python3
"""
Download video dari Instagram dan encode ulang dengan ffmpeg.
Butuh: pip install yt-dlp, dan ffmpeg terpasang di sistem.
"""

import argparse
import os
import subprocess
import sys
from typing import Optional

import yt_dlp


def download_instagram(url: str, output_dir: str = "downloads") -> Optional[str]:
    """Download video Instagram pakai yt-dlp. Mengembalikan path file atau None."""
    os.makedirs(output_dir, exist_ok=True)
    outtmpl = os.path.join(output_dir, "%(id)s.%(ext)s")

    ydl_opts = {
        "outtmpl": outtmpl,
        "format": "best[ext=mp4]/best",
        "quiet": False,
        "no_warnings": False,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(url, download=True)
            if not info:
                return None
            # Path dari template atau fallback cari file terbaru di output_dir
            video_id = info.get("id", "video")
            ext = info.get("ext", "mp4")
            path = os.path.join(output_dir, f"{video_id}.{ext}")
            if os.path.isfile(path):
                return path
            # Fallback: file terbaru di folder
            files = [
                os.path.join(output_dir, f)
                for f in os.listdir(output_dir)
                if f.endswith((".mp4", ".webm", ".mkv"))
            ]
            if files:
                return max(files, key=os.path.getmtime)
            return None
        except yt_dlp.utils.DownloadError as e:
            print(f"Error download: {e}", file=sys.stderr)
            return None


def reencode_video(
    input_path: str,
    output_path: Optional[str] = None,
    video_codec: str = "libx264",
    audio_codec: str = "aac",
    crf: int = 23,
    preset: str = "medium",
) -> Optional[str]:
    """
    Encode ulang video dengan ffmpeg.
    Default: H.264 + AAC, CRF 23, preset medium.
    """
    if output_path is None:
        base, _ = os.path.splitext(input_path)
        output_path = f"{base}_encoded.mp4"

    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        input_path,
        "-c:v",
        video_codec,
        "-crf",
        str(crf),
        "-preset",
        preset,
        "-c:a",
        audio_codec,
        "-b:a",
        "192k",
        output_path,
    ]

    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        return output_path
    except subprocess.CalledProcessError as e:
        print(f"Error encode: {e.stderr if e.stderr else e}", file=sys.stderr)
        return None
    except FileNotFoundError:
        print(
            "ffmpeg tidak ditemukan. Install: https://ffmpeg.org/download.html",
            file=sys.stderr,
        )
        return None


def main():
    parser = argparse.ArgumentParser(
        description="Download video Instagram dan encode ulang (H.264/AAC)."
    )
    parser.add_argument(
        "url",
        help="URL postingan/reel Instagram (contoh: https://www.instagram.com/reel/xxx/)",
    )
    parser.add_argument(
        "-o",
        "--output-dir",
        default="downloads",
        help="Folder simpan file (default: downloads)",
    )
    parser.add_argument(
        "--no-encode",
        action="store_true",
        help="Hanya download, tidak encode ulang",
    )
    parser.add_argument(
        "--crf",
        type=int,
        default=23,
        help="Kualitas video 0–51, lebih rendah lebih bagus (default: 23)",
    )
    parser.add_argument(
        "--preset",
        default="medium",
        choices=["ultrafast", "superfast", "veryfast", "faster", "fast", "medium", "slow", "veryslow"],
        help="Preset encoding ffmpeg (default: medium)",
    )
    args = parser.parse_args()

    print("Download dari Instagram...")
    path = download_instagram(args.url, args.output_dir)
    if not path:
        sys.exit(1)
    print(f"Berhasil: {path}")

    if args.no_encode:
        print("Selesai (tanpa encode).")
        return

    print("Encode ulang...")
    out = reencode_video(path, crf=args.crf, preset=args.preset)
    if out:
        print(f"Video encoded: {out}")
        try:
            os.remove(path)
            print(f"File asli dihapus: {path}")
        except OSError as e:
            print(f"Gagal hapus file asli: {e}", file=sys.stderr)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
