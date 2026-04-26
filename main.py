import requests
import subprocess
import argparse

parser = argparse.ArgumentParser(prog="")
parser.add_argument("filename")

args = parser.parse_args()

def download_reddit_video(url):
    url = url.split("?")[0].rstrip("/") + ".json"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
        "Accept": "text/html,application/json",
        "Accept-Language": "en-US,en;q=0.9",
    }

    print(f"Fetching metadata from {url}...")

    session = requests.Session()

    response = session.get(url, headers=headers)
    print(response)
    if response.status_code != 200:
        print("ERR! Failed to fetch post data. Check the URL.")
        return

    try:
        data = response.json()
        post = data[0]["data"]["children"][0]["data"]

        # get video info
        media = post.get("secure_media")
        if not media or "reddit_video" not in media:
            print("ERR! No Reddit video found in this post.")
            return

        rv = media["reddit_video"]
        fallback_url = rv["fallback_url"]

        # urls
        base_url = "/".join(fallback_url.split("/")[:-1]) + "/"
        video_url = base_url + "CMAF_720.mp4"
        audio_url = base_url + "CMAF_AUDIO_128.mp4"

        title = post["title"].replace(" ", "-")[:60]
        output_file = f"{title}.mp4"

        print(f"[*] Found: {post['title']}")
        print(f"[*] Merging streams into {output_file}...")

        # give a referrer to v.redd.it because it is fucking picky about where the request is coming from
        # this makes me incredibly angry
        header_str = (
            f"User-Agent: {headers['User-Agent']}\r\n"
            f"Referer: https://www.reddit.com/\r\n"
        )

        command = [
            "ffmpeg",
            "-headers",
            header_str,
            "-i",
            video_url,
            "-headers",
            header_str,
            "-i",
            audio_url,
            "-c:v",
            "copy",
            "-c:a",
            "copy",
            "-shortest",  # this makes it faster
            output_file,
            "-y",
        ]

        subprocess.run(command, check=True)
        print(f"\nSuccess! Video saved as {output_file}")

    except Exception as e:
        print(f"ERR! An error occurred: {e}")

if not args.filename:
    print("ERR! Give a reddit link.")
else:
    download_reddit_video(args.filename)