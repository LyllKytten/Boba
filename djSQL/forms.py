from django import forms
from books.models import Author

class AddAuthorForm(forms.Form):
    all_entries = Author.objects.all()
    author_name = forms.CharField(label='Author', max_length=255)
    age = forms.IntegerField(label='Age')
    isDead = forms.BooleanField(label='Is Dead')
    bio = forms.CharField(label='Bio', max_length=255, widget=forms.Textarea)

class AddBookForm(forms.Form):
    choices = {}
    authors = list(Author.objects.values_list('name', flat=True))
    for author in authors:
        choices[author] = author
    name = forms.CharField(label='Name', max_length=255)
    author_name = forms.ChoiceField(label='Author', choices=choices)
    url = forms.CharField(label='URL')
    file = forms.FileField(label='File', required=False)