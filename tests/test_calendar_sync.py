import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../src"))
from calendar_sync import is_holiday, generate_schedule, load_calendars

HOLIDAYS = ["2026-03-03", "2026-03-19"]
JOB_SKIP_ALL = {"job_id": "J1", "name": "A", "skip_weekends": True, "skip_holidays": True}
JOB_NO_SKIP = {"job_id": "J2", "name": "B", "skip_weekends": False, "skip_holidays": False}

def test_is_holiday_true():
    assert is_holiday("2026-03-03", HOLIDAYS) == True

def test_is_holiday_false():
    assert is_holiday("2026-03-04", HOLIDAYS) == False

def test_skip_weekends_reduces_days():
    s_skip = generate_schedule(JOB_SKIP_ALL, HOLIDAYS, 2026, 3)
    s_all = generate_schedule(JOB_NO_SKIP, HOLIDAYS, 2026, 3)
    assert len(s_skip) < len(s_all)

def test_no_skip_returns_all_31_days():
    schedule = generate_schedule(JOB_NO_SKIP, [], 2026, 3)
    assert len(schedule) == 31

def test_load_calendars_has_jobs():
    data = load_calendars()
    assert "jobs" in data and len(data["jobs"]) > 0
