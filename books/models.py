from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=255)
    age = models.IntegerField()
    isDead = models.BooleanField()
    bio = models.TextField()

    class Meta:
        db_table = 'author'
        ordering = ['name']

    def __str__(self):
        return self.name

class Book(models.Model):
    name = models.CharField(max_length=255)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    url = models.URLField(null=True)
    publication_date = models.DateField(null=True)

class BookDetail(models.Model):
    book = models.OneToOneField(Book, on_delete=models.CASCADE, related_name='details')
    file = models.ImageField(upload_to='books/', null=True, blank=True)
