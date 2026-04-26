# super-dumb-reddit-downloader
Fuck you reddit!

Edit: appearently yt-dlp supports downloading reddit videos too, dont use this tool just use yt-dlp lol.

Downloads videos using ffmpeg.

You need to have ffmpeg installed.

NOTES: dont use a vpn when running this because reddit does not like vpns.
I might add an option to use cookies later

## Building 
```
pip install --upgrade cx_Freeze
cxfreeze --script main.py --target-dir sdrd --target-name=sdrd
```

then just move the sdrd folder to any folder you want and add it to your PATH.