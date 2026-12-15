import customtkinter as ctk

from gif import load_gif_frames, start_gif_animation
from reader import read_all_courses


def show_courses(ctx):
    app = ctx["app"]
    scene = ctx["scene"]
    fonts = ctx["fonts"]
    ctx["clear_scene"]()

    course_frame = ctk.CTkScrollableFrame(master=scene)
    course_frame.pack(fill="both", expand=True, padx=75, pady=75)

    for course in read_all_courses():
        title = course.get("title", course["id"])
        btn = ctk.CTkButton(
            master=course_frame,
            text=title,
            height=60,
            corner_radius=12,
            font=fonts["btn"],
            anchor="w",
            command=lambda c=course: show_lessons(ctx, c),
        )
        btn.pack(fill="x", padx=10, pady=5)


def show_lessons(ctx, course):
    app = ctx["app"]
    scene = ctx["scene"]
    fonts = ctx["fonts"]
    gif_state = ctx["gif_state"]
    ctx["clear_scene"]()

    # Левая половина — список уроков
    left_holder = ctk.CTkFrame(master=scene, fg_color="transparent")
    left_holder.place(relx=0.0, rely=0.0, relwidth=0.5, relheight=1.0)

    lesson_frame = ctk.CTkScrollableFrame(master=left_holder)
    lesson_frame.pack(fill="both", expand=True, padx=75, pady=75)

    back_btn = ctk.CTkButton(
        master=lesson_frame,
        text="Назад",
        height=40,
        corner_radius=12,
        font=fonts["btn"],
        command=lambda: show_courses(ctx),
    )
    back_btn.pack(fill="x", padx=10, pady=(5, 15))

    for lesson in course["lessons"]:
        number = lesson["id"].split(".")[1]
        lesson_title = lesson.get("title", lesson["id"])
        btn = ctk.CTkButton(
            master=lesson_frame,
            text=f"Урок {number}. {lesson_title}",
            height=60,
            corner_radius=12,
            font=fonts["btn"],
            anchor="w",
            command=lambda lid=lesson["id"]: print(lid),
        )
        btn.pack(fill="x", padx=10, pady=5)

    # Правая половина — инфа о курсе
    right_holder = ctk.CTkFrame(master=scene, fg_color="transparent")
    right_holder.place(relx=0.5, rely=0.0, relwidth=0.5, relheight=1.0)

    right_inner = ctk.CTkFrame(master=right_holder, fg_color="transparent")
    right_inner.pack(fill="both", expand=True, padx=75, pady=(75, 100))

    # GIF
    frames, delays = load_gif_frames(
        course.get("language"),
        max_width=max(100, right_holder.winfo_width() - 150),
    )
    if frames:
        gif_label = ctk.CTkLabel(master=right_inner, text="")
        gif_label.pack(pady=(0, 20))
        start_gif_animation(app, gif_label, frames, delays, gif_state)

    # Название
    title_label = ctk.CTkLabel(
        master=right_inner,
        text=course.get("title", course["id"]),
        font=fonts["title"],
        text_color="white",
    )
    title_label.pack(pady=(0, 15))

    # Описание
    desc_frame = ctk.CTkScrollableFrame(master=right_inner)
    desc_frame.pack(fill="both", expand=True, pady=(0, 15))

    desc_label = ctk.CTkLabel(
        master=desc_frame,
        text=course.get("description", ""),
        font=fonts["desc"],
        text_color="#C0C0C0",
        justify="left",
        anchor="nw",
        wraplength=max(200, right_holder.winfo_width() - 200),
    )
    desc_label.pack(fill="x", padx=10, pady=10)

    # Автор
    author_label = ctk.CTkLabel(
        master=right_inner,
        text=f"Автор: {course.get('author', '—')}",
        font=fonts["author"],
        text_color="white",
    )
    author_label.pack()