"""Part I: look at the data from outside the website.

Run with:  python MyShell.py
"""
import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "reading_log.settings")

import django  # noqa: E402

django.setup()

from django.contrib.auth.models import User  # noqa: E402

from MainApp.models import Book  # noqa: E402

# Part VII: list users and their ids
for user in User.objects.all():
    print(user.username, user.id)

# Every book, with its id
for book in Book.objects.all():
    print(book.id, book, '-', book.owner)

# Get one book by id and look at its notes (lowercase model name + _set)
first = Book.objects.first()
if first:
    print(first.title, first.date_added)
    for note in first.note_set.all():
        print('  ', note)
