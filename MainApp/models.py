from django.contrib.auth.models import User
from django.db import models


class Book(models.Model):
    """A book the user is reading (like Topic in the Learning Log)."""

    STATUS_CHOICES = [
        ('want', 'Want to read'),
        ('reading', 'Reading'),
        ('finished', 'Finished'),
    ]

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='reading')
    # auto_now_add=True - set this attribute to the current date and time
    date_added = models.DateTimeField(auto_now_add=True)
    # Part VII: every book belongs to a user
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title


class Note(models.Model):
    """Something learned or thought about while reading a book (like Entry)."""

    # many-to-one relationship: many notes can belong to one book
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.text[:50]}..."
