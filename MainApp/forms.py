from django import forms

from .models import Book, Note


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'status']


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['text']
        labels = {'text': ''}
        # make the text area 80 columns wide instead of the default 40
        widgets = {'text': forms.Textarea(attrs={'cols': 80})}
