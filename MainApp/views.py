from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookForm, NoteForm
from .models import Book, Note


def check_owner(book, user):
    """Part VII: make sure the book belongs to the current user."""
    if book.owner != user:
        raise Http404


def index(request):
    """The home page for Reading Log."""
    return render(request, 'MainApp/index.html')


@login_required
def books(request):
    """Show only the books that belong to the logged-in user."""
    books = Book.objects.filter(owner=request.user).order_by('date_added')
    context = {'books': books}
    return render(request, 'MainApp/books.html', context)


@login_required
def book(request, book_id):
    """Show a single book and all its notes."""
    book = get_object_or_404(Book, id=book_id)
    check_owner(book, request.user)
    # -date_added is descending order (newest first)
    notes = book.note_set.order_by('-date_added')
    context = {'book': book, 'notes': notes}
    return render(request, 'MainApp/book.html', context)


@login_required
def new_book(request):
    """Add a new book."""
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = BookForm()
    else:
        # POST data submitted; process data.
        form = BookForm(data=request.POST)
        if form.is_valid():
            new_book = form.save(commit=False)
            new_book.owner = request.user
            new_book.save()
            return redirect('MainApp:books')

    context = {'form': form}
    return render(request, 'MainApp/new_book.html', context)


@login_required
def edit_book(request, book_id):
    """Edit a book's title, author or status."""
    book = get_object_or_404(Book, id=book_id)
    check_owner(book, request.user)

    if request.method != 'POST':
        form = BookForm(instance=book)
    else:
        form = BookForm(instance=book, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('MainApp:book', book_id=book.id)

    context = {'book': book, 'form': form}
    return render(request, 'MainApp/edit_book.html', context)


@login_required
def new_note(request, book_id):
    """Add a new note to a particular book."""
    book = get_object_or_404(Book, id=book_id)
    # Part VII practice problem: users cannot add notes to someone else's book
    check_owner(book, request.user)

    if request.method != 'POST':
        form = NoteForm()
    else:
        form = NoteForm(data=request.POST)
        if form.is_valid():
            # commit=False creates the note without saving it yet,
            # so we can attach it to the book first
            new_note = form.save(commit=False)
            new_note.book = book
            new_note.save()
            return redirect('MainApp:book', book_id=book_id)

    context = {'book': book, 'form': form}
    return render(request, 'MainApp/new_note.html', context)


@login_required
def edit_note(request, note_id):
    """Edit an existing note."""
    note = get_object_or_404(Note, id=note_id)
    book = note.book
    check_owner(book, request.user)

    if request.method != 'POST':
        # Pre-fill the form with the current note
        form = NoteForm(instance=note)
    else:
        form = NoteForm(instance=note, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('MainApp:book', book_id=book.id)

    context = {'note': note, 'book': book, 'form': form}
    return render(request, 'MainApp/edit_note.html', context)
