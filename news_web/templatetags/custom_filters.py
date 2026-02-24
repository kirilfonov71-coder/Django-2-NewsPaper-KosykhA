from django import template
from django.utils.safestring import mark_safe

register = template.Library()

BAD_WORDS = ['редиска', 'плохой', 'лох', 'нехороший', 'дурак']


@register.filter(name='censor')
def censor(value):
    if not isinstance(value, str):
        return value
    for word in BAD_WORDS:
        if word.lower() in value.lower():
            replacement = '*' * len(word)
            value = value.replace(word, replacement)
            value = value.replace(word.capitalize(), replacement)
            value = value.replace(word.upper(), replacement)
    return value