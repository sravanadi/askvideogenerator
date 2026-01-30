import json
import subprocess
import os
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

def assemble_video(script_path, video_assets, audio_assets, output_video):
    with open(script_path, 'r') as f:
        script = json.load(f)
    
    scenes = script['scenes']
    
    # 1. Generate SRT
    srt_path = "temp_captions.srt"
    generate_srt(scenes, srt_path)
    
    # 2. Prepare scene segments
    scene_files = []
    for i, scene in enumerate(scenes):
        video_in = video_assets[i % len(video_assets)]
        audio_in = audio_assets[i % len(audio_assets)]
        duration = scene['duration']
        
        segment_file = f"temp_scene_{i}.mp4"
        
        # Loop video to match duration and attach audio
        cmd = [
            "ffmpeg", "-y",
            "-stream_loop", "-1", "-i", video_in,
            "-i", audio_in,
            "-t", str(duration),
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k",
            "-shortest",
            segment_file
        ]
        subprocess.run(cmd, check=True)
        scene_files.append(segment_file)
    
    # 3. Concatenate scenes
    concat_list = "concat_list.txt"
    with open(concat_list, 'w') as f:
        for fline in scene_files:
            f.write(f"file '{fline}'\n")
            
    temp_concat = "temp_combined.mp4"
    cmd_concat = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", concat_list,
        "-c", "copy",
        temp_concat
    ]
    subprocess.run(cmd_concat, check=True)
    
    # 4. Burn in captions
    cmd_burn = [
        "ffmpeg", "-y",
        "-i", temp_concat,
        "-vf", f"subtitles={srt_path}",
        output_video
    ]
    subprocess.run(cmd_burn, check=True)
    
    # 5. Cleanup
    os.remove(srt_path)
    os.remove(concat_list)
    os.remove(temp_concat)
    for f in scene_files:
        os.remove(f)

if __name__ == "__main__":
    PROJECT_ROOT = "/home/prime/Documents/website_projects/aivideogenerator/ai-video-platform"
    script_json = os.path.join(PROJECT_ROOT, "ai-video-engine/scripts/motivational.json")
    
    video_clips = [
        os.path.join(PROJECT_ROOT, "ai-video-engine/comfyui/output/WanVideo_Test_00001_.webp")
    ]
    
    voice_audios = [
        os.path.join(PROJECT_ROOT, "ai-video-engine/audio/voice/scene1.wav"),
        os.path.join(PROJECT_ROOT, "ai-video-engine/audio/voice/scene2.wav")
    ]
    
    final_output = os.path.join(PROJECT_ROOT, "storage/final_videos/final_test_video.mp4")
    
    assemble_video(script_json, video_clips, voice_audios, final_output)
    print(f"Final video generated: {final_output}")
