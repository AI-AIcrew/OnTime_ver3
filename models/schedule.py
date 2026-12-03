from dataclasses import dataclass, asdict
from typing import Optional
from uuid import uuid4


@dataclass
class Schedule:
    """OnTime 일정 데이터 모델"""
    id: str
    title: str
    location: str
    departure_location: str
    date: str
    start_time: str
    departure_time: str
    travel_minutes: int = 0
    buffer_minutes: int = 10
    preparation_minutes: int = 0
    mobility_mode: str = "walk"
    memo: str = ""
    icon: str = "📅"
    status: str = "예정"
    departure_lat: Optional[float] = None
    departure_lon: Optional[float] = None
    destination_lat: Optional[float] = None
    destination_lon: Optional[float] = None

    @classmethod
    def create(cls, title, location, date, start_time, departure_location="",
               travel_minutes=0, buffer_minutes=10, preparation_minutes=0,
               mobility_mode="walk", memo="", **kwargs):
        return cls(
            id=str(uuid4()), title=title, location=location,
            departure_location=departure_location, date=date,
            start_time=start_time, departure_time=kwargs.pop("departure_time", ""),
            travel_minutes=int(travel_minutes), buffer_minutes=int(buffer_minutes),
            preparation_minutes=int(preparation_minutes), mobility_mode=mobility_mode,
            memo=memo, **kwargs,
        )

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        # 예전 저장 데이터에 새 필드가 없어도 읽을 수 있도록 기본값 보정
        fields = cls.__dataclass_fields__
        cleaned = {k: v for k, v in data.items() if k in fields}
        defaults = {
            "departure_location": "", "travel_minutes": 0,
            "buffer_minutes": 10, "preparation_minutes": 0,
            "mobility_mode": "walk", "memo": "", "icon": "📅",
            "status": "예정", "departure_lat": None, "departure_lon": None,
            "destination_lat": None, "destination_lon": None,
        }
        for key, value in defaults.items():
            cleaned.setdefault(key, value)
        return cls(**cleaned)

    def update(self, **changes):
        allowed = set(self.__dataclass_fields__) - {"id"}
        for key, value in changes.items():
            if key in allowed:
                setattr(self, key, value)
