import sys
import os
import yt_dlp
from moviepy.editor import VideoFileClip
from pydub import AudioSegment

VIDEO_FOLDER = "videos"
AUDIO_FOLDER = "audios"

def download_videos(singer, n):
    os.makedirs(VIDEO_FOLDER, exist_ok=True)

    ydl_opts = {
        'format': 'mp4',
        'outtmpl': f'{VIDEO_FOLDER}/%(title)s.%(ext)s',
        'noplaylist': True,
        'quiet': True
    }

    search_query = f"ytsearch{n}:{singer} songs"

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([search_query])


def convert_to_audio():
    os.makedirs(AUDIO_FOLDER, exist_ok=True)

    for file in os.listdir(VIDEO_FOLDER):
        if file.endswith(".mp4"):
            video_path = os.path.join(VIDEO_FOLDER, file)
            audio_path = os.path.join(AUDIO_FOLDER, file.replace(".mp4", ".mp3"))

            clip = VideoFileClip(video_path)
            clip.audio.write_audiofile(audio_path, verbose=False, logger=None)
            clip.close()


def cut_and_merge(duration, output_file):
    combined = AudioSegment.empty()

    for file in os.listdir(AUDIO_FOLDER):
        if file.endswith(".mp3"):
            audio_path = os.path.join(AUDIO_FOLDER, file)
            audio = AudioSegment.from_mp3(audio_path)

            trimmed = audio[:duration * 1000]
            combined += trimmed

    combined.export(output_file, format="mp3")


def main():
    try:
        if len(sys.argv) != 5:
            print("\nUsage:")
            print("python <program.py> <SingerName> <NumberOfVideos> <AudioDuration> <OutputFileName>\n")
            sys.exit(1)

        singer = sys.argv[1]
        n = int(sys.argv[2])
        duration = int(sys.argv[3])
        output = sys.argv[4]

        if n <= 10 or duration <= 20:
            print("Error: NumberOfVideos must be > 10 and AudioDuration must be > 20")
            sys.exit(1)

        print("Downloading videos...")
        download_videos(singer, n)

        print("Converting videos to audio...")
        convert_to_audio()

        print("Creating mashup...")
        cut_and_merge(duration, output)

        print("\n✅ Mashup created successfully:", output)

    except ValueError:
        print("Error: NumberOfVideos and AudioDuration must be integers.")

    except Exception as e:
        print("Unexpected error occurred:", e)


if __name__ == "__main__":
    main()
