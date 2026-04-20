import re
import sys

def main():
    print(parse(input("HTML: ")))


def parse(s):
    iframe_pattern = r'<iframe.*?src="(https?://(?:www\.)?(?:youtube\.com/embed/|youtu\.be/)([a-zA-Z0-9_-]+)).*?></iframe>'
    match = re.search(iframe_pattern, s)
    if match:
        video_id = match.group(2)
        return f"https://youtu.be/{video_id}"
    else:
        return None

if __name__ == "__main__":
    main()
