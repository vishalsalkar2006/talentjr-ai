with open("media/videos/segments/list.txt", "w") as f:


    for i in range(1, 9):

        f.write(
            f"file 'scene_{i}.mp4'\n"
        )


print("List Created")
