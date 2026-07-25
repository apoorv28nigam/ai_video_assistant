import yt_dlp
from pydub import AudioSegment
import os

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def download_youtube_audio(url: str) -> str:
    output_path = os.path.join(DOWNLOAD_DIR, "%(title)s.%(ext)s")

    strategies = [
        #(
        #     "Default",
        #     {
        #         "format": "bestaudio/best",
        #     },
        # ),
        # (
        #     "Chrome Cookies",
        #     {
        #         "format": "bestaudio/best",
        #         "cookiesfrombrowser": ("chrome",),
        #     },
        # ),
        (
            "Android Client",
            {
                "format": "best",
                "extractor_args": {
                    "youtube": {
                        "player_client": ["android"]
                    }
                },
            },
        ),
    ]

    for strategy_name, strategy in strategies:

        print(f"\nTrying {strategy_name}...")

        ydl_opts = {
            "outtmpl": output_path,
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "wav",
                    "preferredquality": "192",
                }
            ],
            "quiet": True,
            "noplaylist": True,
            **strategy,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:

                info = ydl.extract_info(url, download=True)

                filename = (
                    os.path.splitext(
                        ydl.prepare_filename(info)
                    )[0]
                    + ".wav"
                )

                print(f" Downloaded using {strategy_name}")

                return filename

        except Exception as e:
            print(f"{strategy_name} failed")
            print(e)

    raise Exception("Unable to download the audio.")


def convert_to_wav(input_path: str) -> str:
    """Convert any audio/video file to 16kHz mono WAV."""

    output_path = os.path.splitext(input_path)[0] + "_converted.wav"

    audio = AudioSegment.from_file(input_path)

    audio = audio.set_channels(1)
    audio = audio.set_frame_rate(16000)

    audio.export(output_path, format="wav")

    return output_path

def chunk_audio(wav_path:str,chunk_minutes : int=10)->list:
    audio = AudioSegment.from_wav(wav_path)
    chunk_ms=chunk_minutes * 60 * 1000

    chunks = []

    for i,start in enumerate(range(0,len(audio),chunk_ms)):
        chunk = audio[start:start+chunk_ms]
        chunk_path = f"{wav_path}_chunk_{i}.wav"
        chunk.export(chunk_path,format="wav")
        chunks.append(chunk_path)
    
    return chunks
def process_input(source: str)->list:
    if source.startswith("http://")or source.startswith("https://"):
        print("Detected Youtube URL. Downloading audio...")
        wav_path = download_youtube_audio(source)
    else:
        print("Detected Local File. Converting into WAV...")
        wav_path=convert_to_wav(source)
    
    print("Chunking audio...")
    chunks=chunk_audio(wav_path)
    print(f"Audio ready -{len(chunks)} chunks created.")
    return chunks


if __name__ == "__main__":

    url = "https://youtu.be/Dk4MD6TNiWE?si=FCvSuo5GNK2OzQf8"

    audio_path = download_youtube_audio(url)

    print("Original File :", audio_path)

    converted_path = convert_to_wav(audio_path)

    print("Converted File:", converted_path)

    process_input()