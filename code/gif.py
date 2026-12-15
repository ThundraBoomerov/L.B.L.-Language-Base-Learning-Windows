from pathlib import Path

from PIL import Image, ImageTk

GIFS_DIR = Path(__file__).resolve().parent.parent / "resources" / "gifs"


def load_gif_frames(language, max_width):
    if not language:
        return [], []
    path = GIFS_DIR / f"{language}.gif"
    if not path.is_file():
        return [], []
    try:
        im = Image.open(path)
    except OSError:
        return [], []

    frames, delays = [], []
    try:
        while True:
            frame = im.convert("RGBA")
            if max_width and frame.width > max_width:
                ratio = max_width / frame.width
                frame = frame.resize(
                    (max_width, max(1, int(frame.height * ratio))),
                    Image.LANCZOS,
                )
            frames.append(ImageTk.PhotoImage(frame))
            delays.append(im.info.get("duration", 100))
            im.seek(im.tell() + 1)
    except EOFError:
        pass
    return frames, delays


def start_gif_animation(app, label, frames, delays, gif_state):
    if not frames:
        return

    def tick(i=0):
        label.configure(image=frames[i])
        label.image = frames[i]
        gif_state["job"] = app.after(delays[i], tick, (i + 1) % len(frames))

    tick(0)


def stop_gif(app, gif_state):
    if gif_state.get("job") is not None:
        app.after_cancel(gif_state["job"])
        gif_state["job"] = None