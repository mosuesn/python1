import os, time, shutil

# ======= settings =======
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ANIM_DIR = os.path.join(BASE_DIR, "animations")
FPS = 5

# 10 symbols: first = darkest
STYLES = [" .:-=+*#%@", " .,:;+xX#@", "0123456789"]


# ======= read file =======
def load_frames(path):
    file = open(path, "r")
    txt = file.read()
    file.close()

    frames = []
    temp_frame = []

    for line in txt.splitlines():
        if line.strip() == "===FRAME===":
            if temp_frame:
                frames.append(temp_frame)
            temp_frame = []
        else:
            temp_frame.append(line.strip())

    if temp_frame:
        frames.append(temp_frame)

    for i in range(len(frames)):
        width = 0
        for row in frames[i]:
            if len(row) > width:
                width = len(row)

        new_frame = []
        for row in frames[i]:
            fixed = ""
            for ch in row:
                if ch in "0123456789":
                    fixed += ch
                else:
                    fixed += "0"
            while len(fixed) < width:
                fixed += "0"
            new_frame.append(fixed)

        frames[i] = new_frame

    return frames


# ======= symbols =======
def build_table(style, threshold):
    symbols = ""
    for d in range(10):
        if d < threshold:
            symbols += " "
        else:
            symbols += style[d]

    return str.maketrans("0123456789", symbols)


# ======= pick file =======
def pick_file():
    files = []
    for f in sorted(os.listdir(ANIM_DIR)):
        if f.endswith(".txt"):
            files.append(f)

    if len(files) == 0:
        print(f"No .txt files in {ANIM_DIR}")
        return None

    print("Animations:")
    for i in range(len(files)):
        print(f"  {i + 1}. {files[i]}")

    choice = input("Pick a number (Enter to quit): ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(files):
        return files[int(choice) - 1]
    return None


# ======= ctrlc menu =======
def menu(paused):
    if paused:
        print("\n[paused]  p pause   q quit   Enter continue")
    else:
        print("\n[playing]  p pause   q quit   Enter continue")
    print("f faster  s slower  r reverse  n next  b back  c style  + / - threshold")

    return input("> ").strip().lower()


# ======= main loop =======
def play(frames, name):
    speed = 1.0
    reverse = False
    style_index = 0
    threshold = 0
    table = build_table(STYLES[style_index], threshold)

    frame_index = 0
    step = 0
    shown = 0
    window_start = time.perf_counter()
    actual_fps = 0.0
    paused = False
    running = True

    max_h = 0
    max_w = 0
    for f in frames:
        if len(f) > max_h:
            max_h = len(f)
        if len(f[0]) > max_w:
            max_w = len(f[0])

    cols, rows = shutil.get_terminal_size()
    if max_h + 2 > rows or max_w > cols:
        print(f"frames are {max_w} x {max_h}, window is {cols} x {rows}. Make the window bigger.")
        input("Press Enter to start anyway...")

    while running:
        try:
            if paused and step == 0:
                time.sleep(0.1)
                continue

            target = 1 / (FPS * speed)
            start = time.perf_counter()

            if step != 0:
                frame_index = (frame_index + step) % len(frames)
                step = 0

            frame_text = "\n".join(frames[frame_index]).translate(table)

            direction = "reverse" if reverse else "forward"
            total = len(frames)
            status = (f"{name} | frame {frame_index + 1}/{total} | fps {actual_fps:.1f} | "
                      f"speed {speed:g}x | {direction} | style {style_index} | threshold {threshold}")

            os.system("cls")
            print(frame_text)
            print("\n" + status, end="")
            shown += 1

            now = time.perf_counter()
            if now - window_start >= 1:
                actual_fps = shown / (now - window_start)
                shown = 0
                window_start = now

            work = time.perf_counter() - start
            if work < target and not paused:
                time.sleep(target - work)

            if not paused:
                if reverse:
                    frame_index = (frame_index - 1) % len(frames)
                else:
                    frame_index = (frame_index + 1) % len(frames)

        except KeyboardInterrupt:
            choice = menu(paused)

            if choice == "p":
                paused = not paused

            elif choice == "q":
                running = False

            elif choice == "f":
                speed = min(speed * 2, 4.0)

            elif choice == "s":
                speed = max(speed / 2, 0.25)

            elif choice == "r":
                reverse = not reverse

            elif choice == "n":
                paused = True
                step = 1

            elif choice == "b":
                paused = True
                step = -1

            elif choice == "c":
                style_index = (style_index + 1) % len(STYLES)
                table = build_table(STYLES[style_index], threshold)

            elif choice == "+":
                threshold = min(threshold + 1, 9)
                table = build_table(STYLES[style_index], threshold)

            elif choice == "-":
                threshold = max(threshold - 1, 0)
                table = build_table(STYLES[style_index], threshold)

            shown = 0
            window_start = time.perf_counter()


# ======= start program =======
try:
    name = pick_file()
    if name is not None:
        frames = load_frames(os.path.join(ANIM_DIR, name))
        if len(frames) == 0:
            print(f"No frames found in {name}")
        else:
            play(frames, name)
except KeyboardInterrupt:
    print("\nStopped.")