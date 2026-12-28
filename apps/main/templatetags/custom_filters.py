from django import template

from apps.main.consts import ContactStatus

register = template.Library()


@register.filter(name="underscorize")
def underscorize(value: str) -> str:
    """
    Convert spaces in the given string to underscores.

    Args:
        value (str): The input string.

    Returns:
        str: The string with spaces replaced by underscores.
    """
    return value.replace(" ", "_")


@register.simple_tag
def contact_status_choices():
    """Return the choices for the contact status field."""
    return ContactStatus.choices()
