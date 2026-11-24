from datetime import date, datetime
from django import template

register = template.Library()


@register.filter
def format_data(value, year=None):
    try:
        year = int(year) if year else date.today().year
        parsed = datetime.strptime(f"{str(value).strip()}/{year}", "%d/%m/%Y")
    except (ValueError, TypeError):
        return "Невірна дата"

    return parsed.strftime("%d/%m/%Y")



