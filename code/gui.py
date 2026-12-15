import ctypes
import customtkinter as ctk

from gif import stop_gif
from scenes import show_courses


def run_app():
    user32 = ctypes.windll.user32
    width = user32.GetSystemMetrics(0)
    height = user32.GetSystemMetrics(1)

    app = ctk.CTk()
    app.title("LBL v.0.0.1 beta")
    app.iconbitmap("LBL.ico")

    app.update_idletasks()
    screen_w = app.winfo_screenwidth()
    screen_h = app.winfo_screenheight()
    Sx = (screen_w - width) // 2
    Sy = (screen_h - height) // 2
    app.geometry(f"{width}x{height}+{Sx}+{Sy}")

    app.attributes('-fullscreen', True)
    app.bind("<Escape>", lambda event: app.attributes('-fullscreen', False))

    def toggle_fullscreen(event=None):
        current = app.attributes('-fullscreen')
        app.attributes('-fullscreen', not current)

    app.bind("<F11>", toggle_fullscreen)

    fonts = {
        "btn":    ctk.CTkFont(size=20, weight="bold"),
        "title":  ctk.CTkFont(size=36, weight="bold"),
        "desc":   ctk.CTkFont(size=26),
        "author": ctk.CTkFont(size=26),
    }

    scene = ctk.CTkFrame(master=app, fg_color="transparent")
    scene.pack(fill="both", expand=True)

    gif_state = {"job": None}

    def clear_scene():
        stop_gif(app, gif_state)
        for child in scene.winfo_children():
            child.destroy()

    ctx = {
        "app": app,
        "scene": scene,
        "clear_scene": clear_scene,
        "fonts": fonts,
        "gif_state": gif_state,
    }

    show_courses(ctx)
    app.mainloop()