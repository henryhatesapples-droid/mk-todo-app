from datetime import date

MAX_TITLE = 120


class InvalidTask(ValueError):
    pass


def clean_title(raw: str) -> str:
    title = raw.strip()
    if not title:
        raise InvalidTask("Een taak heeft een titel nodig.")
    if len(title) > MAX_TITLE:
        raise InvalidTask(f"Een titel mag maximaal {MAX_TITLE} tekens zijn.")
    return title


def clean_due(raw: str | None, today: date) -> date | None:
    if not raw:
        return None
    try:
        due = date.fromisoformat(raw)
    except ValueError as exc:
        raise InvalidTask("Gebruik een datum als 2026-12-31.") from exc
    if due < today:
        raise InvalidTask("De deadline ligt in het verleden.")
    return due
