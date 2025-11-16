# A python script to convert CDA files to MP3 format using pydub and ffmpeg
# Just a curious script for personal use
import subprocess
import os

#Set CD Drive Path
CD_DRIVE = "D:"

#Output folder
OUTPUT_DIR = "mp3_output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

#Number of tracks on the CD
NUM_TRACKS = 13

def rip_track(track_number):
    input_track = f"{CD_DRIVE}/Track{track_number}.cda"
    output_mp3 = os.path.join(OUTPUT_DIR, f"Track{track_number:02}.mp3")

    print(f"Converting Track {track_number} → {output_mp3}")

    cmd = [
        "ffmpeg",
        "-i", input_track, # CDA Track
        "-codec:a", "libmp3lame",
        "-b:a", "320k", # MP3 quality
        output_mp3
    ]

    subprocess.run(cmd, check=True)

def main():
    for i in range(1, NUM_TRACKS + 1):
        try:
            rip_track(i)
        except Exception as e:
            print(f"Failed to convert track {i}: {e}")

if __name__ == "__main__":
    main()

