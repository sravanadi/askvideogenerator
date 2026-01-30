import datetime

def format_timestamp(seconds):
    td = datetime.timedelta(seconds=seconds)
    total_seconds = int(td.total_seconds())
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds_int = divmod(remainder, 60)
    milliseconds = int(td.microseconds / 1000)
    return f"{hours:02}:{minutes:02}:{seconds_int:02},{milliseconds:03}"

def generate_srt(scenes, output_path):
    with open(output_path, 'w', encoding='utf-8') as f:
        current_time = 0.0
        for i, scene in enumerate(scenes, 1):
            start_time = current_time
            end_time = current_time + scene['duration']
            
            f.write(f"{i}\n")
            f.write(f"{format_timestamp(start_time)} --> {format_timestamp(end_time)}\n")
            f.write(f"{scene['text']}\n\n")
            
            current_time = end_time

if __name__ == "__main__":
    sample_scenes = [
        {"text": "Fear grows in silence.", "duration": 2.0},
        {"text": "Then it begins to whisper.", "duration": 3.0}
    ]
    output_srt = "captions.srt"
    generate_srt(sample_scenes, output_srt)
    print(f"Generated {output_srt}")
