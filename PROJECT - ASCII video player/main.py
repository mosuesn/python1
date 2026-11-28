import os, time, shutil

def load_frames(path):
    frames = []
    breaker = "===FRAME==="

    with open(path, "r") as file:
        txt = file.read()

    temp_frame = []

    for line in txt.splitlines():
        if breaker in line:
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

# clear command for this OS
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ANIM_DIR = os.path.join(BASE_DIR, "animations")
EXPORT_DIR = os.path.join(BASE_DIR, "exports")
FPS = 5

# 10 symbols each, darkest to brightest
STYLES = [" .:-=+*#%@", " .,:;+xX#@", "0123456789"]

def build_table(style, threshold):
    # digit -> symbol, or space if too dark
    symbols = ""
    for d in range(10):
        if d < threshold:
            symbols += " "
        else:
            symbols += style[d]
    return str.maketrans("0123456789", symbols)

def export_frame(text, name, number):
    # make the exports folder if it's missing
    os.makedirs(EXPORT_DIR, exist_ok=True)
    file_name = name.replace(".txt", "") + "_frame" + str(number) + ".txt"
    out_path = os.path.join(EXPORT_DIR, file_name)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")

    return out_path

def pick_file():
    files = []
    for f in sorted(os.listdir(ANIM_DIR)):
        if f.endswith(".txt"):
            files.append(f)

    if not files:
        print(f"No .txt files in {ANIM_DIR}")
        return None

    print("Animations:")
    for i in range(len(files)):
        print(f"  {i + 1}. {files[i]}")

    choice = input("Pick a number (Enter to quit): ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(files):
        return files[int(choice) - 1]
    return None

def menu(paused):
    state = "paused" if paused else "playing"
    print(f"\n[{state}]  p pause   e export   q quit   Enter continue")
    print("f faster  s slower  r reverse  n next  b back  c style  + / - threshold")
    return input("> ").strip().lower()

def play(frames, name):
    speed = 1.0                      # 0.25x to 4x
    reverse = False
    style_index = 0
    threshold = 0
    table = build_table(STYLES[style_index], threshold)
    frame_index = 0                  # frame currently shown
    step = 0                         # frames to step (n/b)
    shown = 0                        # frames shown this second
    window_start = time.perf_counter()
    actual_fps = 0.0
    paused = False
    running = True

    # warn if window too small
    max_h = max(len(f) for f in frames)
    max_w = max(len(f[0]) for f in frames)
    cols, rows = shutil.get_terminal_size()
    if max_h + 2 > rows or max_w > cols:
        print(f"Warning: frames are {max_w} x {max_h}, window is {cols} x {rows}. Enlarge the window.")
        input("Press Enter to start anyway...")

    while running:
        try:
            if paused and step == 0:
                time.sleep(0.1)      # paused: don't redraw
                continue

            target = 1 / (FPS * speed)   # seconds per frame
            start = time.perf_counter()

            if step != 0:            # n/b step
                frame_index = (frame_index + step) % len(frames)
                step = 0

            frame_text = "\n".join(frames[frame_index]).translate(table)   # build text before clearing
            direction = "reverse" if reverse else "forward"
            status = (f"{name} | frame {frame_index + 1}/{len(frames)} | fps {actual_fps:.1f} | "
                      f"speed {speed:g}x | {direction} | style {style_index} | threshold {threshold}")
            os.system("cls")
            print(frame_text)
            print("\n" + status, end="")   # cursor stays at end of line
            shown += 1

            # real fps, updated each second
            now = time.perf_counter()
            if now - window_start >= 1:
                actual_fps = shown / (now - window_start)
                shown = 0
                window_start = now

            # wait the rest of the frame time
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
            elif choice == "e":
                frame_text = "\n".join(frames[frame_index]).translate(table)
                out_path = export_frame(frame_text, name, frame_index + 1)
                print(f"saved: {out_path}")
                paused = True        # pause so you can see the message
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
            shown = 0                # reset fps count
            window_start = time.perf_counter()

try:
    name = pick_file()
    if name is not None:
        frames = load_frames(os.path.join(ANIM_DIR, name))
        if not frames:
            print(f"No frames found in {name}")
        else:
            play(frames, name)
except KeyboardInterrupt:
    print("\nStopped.")
