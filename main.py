import whisper
import os
import subprocess
import argparse

def format_timestamp(seconds):
    """Converts seconds to SRT timestamp format."""
    millis = int((seconds - int(seconds)) * 1000)
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    seconds = int(seconds % 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d},{millis:03d}"

def generate_subtitle(result, output_path, output_format):
    """Generates and saves a subtitle file from the transcription result."""
    if output_format == "srt":
        with open(output_path, "w", encoding="utf-8") as srt_file:
            for i, segment in enumerate(result["segments"]):
                start_time = format_timestamp(segment["start"])
                end_time = format_timestamp(segment["end"])
                text = segment["text"].strip()
                srt_file.write(f"{i + 1}\n")
                srt_file.write(f"{start_time} --> {end_time}\n")
                srt_file.write(f"{text}\n\n")
    elif output_format == "vtt":
        with open(output_path, "w", encoding="utf-8") as vtt_file:
            vtt_file.write("WEBVTT\n\n")
            for segment in result["segments"]:
                start_time = format_timestamp(segment["start"]).replace(",", ".")
                end_time = format_timestamp(segment["end"]).replace(",", ".")
                text = segment["text"].strip()
                vtt_file.write(f"{start_time} --> {end_time}\n")
                vtt_file.write(f"{text}\n\n")

def process_videos(folder_path, output_dir, model_name, language, task, formats, keep_audio, output_format):
    """
    Finds video files in a folder, converts them to MP3, and generates translated subtitles.
    """
    model = whisper.load_model(model_name)

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for filename in os.listdir(folder_path):
        if os.path.splitext(filename)[1] in formats:
            video_path = os.path.join(folder_path, filename)
            mp3_path = os.path.join(output_dir, os.path.splitext(filename)[0] + ".mp3")
            subtitle_path = os.path.join(output_dir, os.path.splitext(filename)[0] + f".{output_format}")

            print(f"Converting {video_path} to {mp3_path}...")
            subprocess.run(["ffmpeg", "-i", video_path, "-q:a", "0", "-map", "a", mp3_path, "-y"], check=True)

            print(f"Transcribing and translating {mp3_path}...")
            # Using the transcribe function which is more suitable for long audio
            result = model.transcribe(mp3_path, task=task, language=language)

            print(f"Generating {output_format} subtitles for {subtitle_path}...")
            generate_subtitle(result, subtitle_path, output_format)

            if not keep_audio:
                print(f"Cleaning up {mp3_path}...")
                os.remove(mp3_path)

            print(f"Finished processing {filename}.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transcribe and translate videos using Whisper.")
    parser.add_argument("--folder_path", type=str, default=".", help="The path to the directory containing the video files.")
    parser.add_argument("--output_dir", type=str, default=".", help="The path to the directory where the output files will be saved.")
    parser.add_argument("--model", type=str, default="base", help="The name of the Whisper model to use (e.g., 'tiny', 'base', 'small', 'medium', 'large').")
    parser.add_argument("--language", type=str, default=None, help="The language of the audio. If not specified, Whisper will auto-detect the language.")
    parser.add_argument("--task", type=str, default="translate", help="The task to perform (e.g., 'transcribe', 'translate').")
    parser.add_argument("--formats", type=str, nargs="+", default=[".mkv", ".mp4"], help="A list of video formats to process.")
    parser.add_argument("--keep_audio", action="store_true", help="Keep the intermediate audio file.")
    parser.add_argument("--output_format", type=str, default="srt", help="The desired output format for the subtitles (e.g., 'srt', 'vtt').")
    args = parser.parse_args()

    process_videos(args.folder_path, args.output_dir, args.model, args.language, args.task, args.formats, args.keep_audio, args.output_format)

