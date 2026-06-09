import os
import subprocess

for i in range(1, 9):

    image = f"media/images/scene_{i}.png"
    audio = f"media/audio/scene_{i}.mp3"

    output = f"media/videos/segments/scene_{i}.mp4"

    cmd = [
        "ffmpeg",
        "-y",
        "-loop", "1",
        "-i", image,
        "-i", audio,
        "-c:v", "libx264",
        "-tune", "stillimage",
        "-c:a", "aac",
        "-b:a", "192k",
        "-pix_fmt", "yuv420p",
        "-shortest",
        output
    ]

    subprocess.run(cmd)

    print(f"Created {output}")


    print("All Segments Created")
