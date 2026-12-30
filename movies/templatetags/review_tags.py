import re

from django import template
from django.conf import settings
from django.utils.html import escape
from django.utils.safestring import mark_safe
from django.utils.text import slugify


register = template.Library()


@register.filter
def review_text(text):
    text = str(escape(text))
    text = re.sub(r"\*\*([^\n]+?)\*\*", r"<strong>\1</strong>", text)
    return mark_safe(text.replace("\n", "<br>"))


@register.filter
def avatar_path(user):
    for extension in (".webp", ".png", ".jpg"):
        filename = "avatars/" + slugify(user.username) + extension
        if (settings.BASE_DIR / "static" / filename).is_file():
            return filename
    return ""
