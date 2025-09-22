from django import template

register = template.Library()

@register.filter(name='remove_chars')
def remove_chars(value, arg):
    """Removes all values of arg from the given string"""
    for character in arg:
        value = value.replace(character, '')
    return value