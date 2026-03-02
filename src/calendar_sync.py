import json, os, datetime

MOCK_PATH = os.path.join(os.path.dirname(__file__), "../mock_data/calendars.json")

def load_calendars() -> dict:
    with open(MOCK_PATH) as f:
        return json.load(f)

def is_holiday(date_str: str, holidays: list) -> bool:
    return date_str in holidays

def generate_schedule(job: dict, holidays: list, year: int, month: int) -> list:
    """Gera datas de execução para o mês, excluindo feriados e fins de semana se necessário."""
    schedule = []
    import calendar
    days_in_month = calendar.monthrange(year, month)[1]

    for day in range(1, days_in_month + 1):
        date = datetime.date(year, month, day)
        date_str = date.isoformat()

        if job.get("skip_weekends") and date.weekday() >= 5:
            continue
        if job.get("skip_holidays") and is_holiday(date_str, holidays):
            continue

        schedule.append(date_str)

    return schedule

def sync_calendars():
    data = load_calendars()
    holidays = data["holidays"]
    results = []

    for job in data["jobs"]:
        schedule = generate_schedule(job, holidays, 2026, 3)
        results.append({
            "job_id": job["job_id"],
            "name": job["name"],
            "execution_days": len(schedule),
            "schedule": schedule[:5]  # Show first 5 days
        })
        print(f"📅 [{job['job_id']}] {job['name']} — {len(schedule)} dias de execução em Mar/2026")

    return results

if __name__ == "__main__":
    sync_calendars()
