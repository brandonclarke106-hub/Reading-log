"""Defines URL patterns for MainApp."""
from django.urls import path

from . import views

app_name = 'MainApp'

urlpatterns = [
    # Home page
    path('', views.index, name='index'),
    # Page that shows all of the user's books
    path('books/', views.books, name='books'),
    # Detail page for a single book
    path('books/<int:book_id>/', views.book, name='book'),
    # Page for adding a new book
    path('new_book/', views.new_book, name='new_book'),
    # Page for editing a book
    path('edit_book/<int:book_id>/', views.edit_book, name='edit_book'),
    # Page for adding a new note to a book
    path('new_note/<int:book_id>/', views.new_note, name='new_note'),
    # Page for editing a note
    path('edit_note/<int:note_id>/', views.edit_note, name='edit_note'),
]
