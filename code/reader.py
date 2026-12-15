from pathlib import Path

COURSES_DIR = Path(__file__).resolve().parent.parent / "courses" #Из папки code в папку courses


def parse_kv_file(path): #Сборщик курса
    data = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                data[k.strip()] = v.strip().strip('"').replace("\\n", "\n")
    return data #Возвращение словаря

def lesson_sort_key(path):
    return int(path.stem.split(".")[1])

def read_all_courses(courses_dir=COURSES_DIR):
    courses = []
    if not courses_dir.is_dir():
        return courses

    for path in sorted(courses_dir.iterdir()):
        course_file = path / "course.txt"
        if not course_file.is_file():
            continue
        try:
            course = parse_kv_file(course_file)
        except OSError:
            continue

        course["id"] = path.name
        course["lessons"] = []

        for f in sorted(path.glob("l.*.txt"), key=lesson_sort_key):
            try:
                lesson = parse_kv_file(f)
            except OSError:
                continue
            lesson["id"] = f.stem
            course["lessons"].append(lesson)
        course["lessons_count"] = len(course["lessons"])
        courses.append(course)

    return courses