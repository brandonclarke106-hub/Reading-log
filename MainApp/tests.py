from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Book, Note


class ReadingLogTests(TestCase):
    def setUp(self):
        self.alice = User.objects.create_user('alice', password='Shelf-life-2024')
        self.bob = User.objects.create_user('bob', password='Shelf-life-2024')
        self.book = Book.objects.create(title='Dune', author='Frank Herbert', owner=self.alice)
        self.note = Note.objects.create(book=self.book, text='Spice must flow.')

    def test_home_page_is_public(self):
        self.assertContains(self.client.get(reverse('MainApp:index')), 'Track your reading')

    def test_pages_require_login(self):
        for url in [reverse('MainApp:books'), reverse('MainApp:book', args=[self.book.id]),
                    reverse('MainApp:new_book'), reverse('MainApp:new_note', args=[self.book.id]),
                    reverse('MainApp:edit_note', args=[self.note.id])]:
            response = self.client.get(url)
            self.assertRedirects(response, f"{reverse('users:login')}?next={url}")

    def test_register_logs_in_and_redirects_home(self):
        response = self.client.post(reverse('users:register'), {
            'username': 'carol', 'password1': 'Page-turner-77', 'password2': 'Page-turner-77'})
        self.assertRedirects(response, reverse('MainApp:index'))
        self.assertIn('_auth_user_id', self.client.session)

    def test_login_and_logout_pages(self):
        response = self.client.post(reverse('users:login'), {
            'username': 'alice', 'password': 'Shelf-life-2024', 'next': '/'})
        self.assertRedirects(response, '/')
        response = self.client.post(reverse('users:logout'))
        self.assertContains(response, 'You have been logged out')

    def test_user_sees_only_their_books(self):
        Book.objects.create(title="Bob's Book", owner=self.bob)
        self.client.force_login(self.alice)
        page = self.client.get(reverse('MainApp:books'))
        self.assertContains(page, 'Dune')
        self.assertNotContains(page, "Bob&#x27;s Book")

    def test_new_book_belongs_to_current_user(self):
        self.client.force_login(self.bob)
        self.client.post(reverse('MainApp:new_book'), {'title': 'Emma', 'author': 'Austen', 'status': 'want'})
        self.assertEqual(Book.objects.get(title='Emma').owner, self.bob)

    def test_add_and_edit_note(self):
        self.client.force_login(self.alice)
        self.client.post(reverse('MainApp:new_note', args=[self.book.id]), {'text': 'Fear is the mind-killer.'})
        self.assertTrue(self.book.note_set.filter(text__startswith='Fear').exists())
        self.client.post(reverse('MainApp:edit_note', args=[self.note.id]), {'text': 'Edited.'})
        self.note.refresh_from_db()
        self.assertEqual(self.note.text, 'Edited.')

    def test_other_users_cannot_see_or_change_my_data(self):
        """Part VII: direct URLs to someone else's data give 404, including the practice problem."""
        self.client.force_login(self.bob)
        self.assertEqual(self.client.get(reverse('MainApp:book', args=[self.book.id])).status_code, 404)
        self.assertEqual(self.client.get(reverse('MainApp:edit_book', args=[self.book.id])).status_code, 404)
        self.assertEqual(self.client.get(reverse('MainApp:edit_note', args=[self.note.id])).status_code, 404)
        response = self.client.post(reverse('MainApp:new_note', args=[self.book.id]), {'text': 'Hacked!'})
        self.assertEqual(response.status_code, 404)
        self.assertFalse(Note.objects.filter(text='Hacked!').exists())
        self.client.post(reverse('MainApp:edit_note', args=[self.note.id]), {'text': 'Hacked!'})
        self.note.refresh_from_db()
        self.assertEqual(self.note.text, 'Spice must flow.')

    def test_missing_book_is_404(self):
        self.client.force_login(self.alice)
        self.assertEqual(self.client.get(reverse('MainApp:book', args=[999])).status_code, 404)
