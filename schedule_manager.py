
import uuid
import streamlit as st


def initialize_schedules():
    """일정 목록이 없으면 빈 목록으로 초기화합니다."""
    if "schedules" not in st.session_state:
        st.session_state["schedules"] = []


def add_schedule(schedule_data):
    """새 일정을 등록합니다."""
    initialize_schedules()

    schedule = {
        "id": str(uuid.uuid4()),
        "title": schedule_data.get("title", ""),
        "location": schedule_data.get("location", ""),
        "departure_location": schedule_data.get("departure_location", ""),
        "date": schedule_data.get("date", ""),
        "start_time": schedule_data.get("start_time", ""),
        "departure_time": schedule_data.get("departure_time", ""),
        "mobility": schedule_data.get("mobility", "walk"),
        "travel_minutes": schedule_data.get("travel_minutes", 0),
        "preparation_minutes": schedule_data.get("preparation_minutes", 0),
        "buffer_minutes": schedule_data.get("buffer_minutes", 10),
        "memo": schedule_data.get("memo", ""),
        "status": schedule_data.get("status", "예정"),
        "latitude": schedule_data.get("latitude"),
        "longitude": schedule_data.get("longitude"),
    }

    st.session_state["schedules"].append(schedule)
    return schedule["id"]


def update_schedule(schedule_id, updated_data):
    """ID가 일치하는 일정을 수정합니다."""
    initialize_schedules()

    for schedule in st.session_state["schedules"]:
        if schedule["id"] == schedule_id:
            schedule.update(updated_data)
            return True

    return False


def delete_schedule(schedule_id):
    """ID가 일치하는 일정을 삭제합니다."""
    initialize_schedules()

    before_count = len(st.session_state["schedules"])

    st.session_state["schedules"] = [
        schedule
        for schedule in st.session_state["schedules"]
        if schedule["id"] != schedule_id
    ]

    return len(st.session_state["schedules"]) < before_count


def get_schedules():
    """전체 일정을 반환합니다."""
    initialize_schedules()
    return st.session_state["schedules"]


def get_schedule(schedule_id):
    """특정 ID의 일정을 반환합니다."""
    initialize_schedules()

    for schedule in st.session_state["schedules"]:
        if schedule["id"] == schedule_id:
            return schedule

    return None
