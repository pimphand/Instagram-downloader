# Instagram Video Download & Encode

Download video dari Instagram (post/reel) lalu encode ulang ke H.264/AAC (MP4) dengan ffmpeg.

## Kebutuhan

- **Python 3.10+**
- **ffmpeg** (untuk encode ulang)

### Install ffmpeg

- **macOS:** `brew install ffmpeg`
- **Ubuntu/Debian:** `sudo apt install ffmpeg`
- **Windows:** unduh dari [ffmpeg.org](https://ffmpeg.org/download.html)

## Setup

```bash
cd /Users/bandit/Youtube
pip3 install -r requirements.txt
# atau: python3 -m pip install -r requirements.txt
```

## Cara Pakai

**Download + encode (default):**
```bash
python instagram_download_encode.py "https://www.instagram.com/reel/ABC123/"
```

**Simpan di folder lain:**
```bash
python instagram_download_encode.py "https://www.instagram.com/p/XYZ/" -o ./my_videos
```

**Hanya download (tanpa encode):**
```bash
python instagram_download_encode.py "https://www.instagram.com/reel/ABC123/" --no-encode
```

**Atur kualitas encode (CRF 18 = lebih bagus, file lebih besar):**
```bash
python instagram_download_encode.py "URL" --crf 18 --preset slow
```

Hasil download ada di folder `downloads/`. File yang sudah di-encode bernama `*_encoded.mp4`.

## Catatan

- Instagram bisa membatasi akses; untuk akun privat atau konten tertentu mungkin perlu login (cookies) di yt-dlp.
- Gunakan hanya untuk konten yang Anda punya hak atau izin untuk unduh dan olah.
