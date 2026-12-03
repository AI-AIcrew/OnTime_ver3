import json
from pathlib import Path
from models.schedule import Schedule

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_FILE = DATA_DIR / "schedules.json"


def load_schedules():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            return []
        return [Schedule.from_dict(item) for item in data if isinstance(item, dict)]
    except (json.JSONDecodeError, TypeError, KeyError) as exc:
        raise ValueError(f"일정 파일을 읽을 수 없습니다: {exc}") from exc


def save_schedules(schedules):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    temp = DATA_FILE.with_suffix(".tmp")
    with temp.open("w", encoding="utf-8") as f:
        json.dump([s.to_dict() for s in schedules], f, ensure_ascii=False, indent=2)
    temp.replace(DATA_FILE)


def add_schedule(schedule):
    schedules = load_schedules()
    if any(s.id == schedule.id for s in schedules):
        raise ValueError("이미 존재하는 일정 ID입니다.")
    schedules.append(schedule)
    save_schedules(schedules)


def update_schedule(schedule_id, **changes):
    schedules = load_schedules()
    for item in schedules:
        if item.id == schedule_id:
            item.update(**changes)
            save_schedules(schedules)
            return True
    return False


def delete_schedule(schedule_id):
    schedules = load_schedules()
    updated = [s for s in schedules if s.id != schedule_id]
    if len(updated) == len(schedules):
        return False
    save_schedules(updated)
    return True


def get_schedule(schedule_id):
    return next((s for s in load_schedules() if s.id == schedule_id), None)
