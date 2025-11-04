# Whisper Video Transcriber

This script uses OpenAI's Whisper to transcribe and translate video files.

## Usage

```
python main.py --folder_path <path_to_videos> --output_dir <path_to_output> --model <model_name> --language <language> --task <task> --formats <formats> --keep_audio --output_format <output_format>
```

### Arguments

*   `--folder_path`: The path to the directory containing the video files. Defaults to the current directory.
*   `--output_dir`: The path to the directory where the output files will be saved. Defaults to the current directory.
*   `--model`: The name of the Whisper model to use (e.g., 'tiny', 'base', 'small', 'medium', 'large'). Defaults to 'base'.
*   `--language`: The language of the audio. If not specified, Whisper will auto-detect the language.
*   `--task`: The task to perform (e.g., 'transcribe', 'translate'). Defaults to 'translate'.
*   `--formats`: A list of video formats to process. Defaults to ['.mkv', '.mp4'].
*   `--keep_audio`: Keep the intermediate audio file. Defaults to False.
*   `--output_format`: The desired output format for the subtitles (e.g., 'srt', 'vtt'). Defaults to 'srt'.