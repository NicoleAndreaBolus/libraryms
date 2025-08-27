from django.db import models
from django.core.exceptions import ValidationError

class BookRecord(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique=True)
    published_date = models.DateField()
    genre = models.CharField(max_length=100)
    date_added = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if not self.title:
            raise ValidationError("Title is required.")
        if not self.author:
            raise ValidationError("Author is required.")
        if not self.isbn:
            raise ValidationError("ISBN is required.")
        if not self.genre:
            raise ValidationError("Genre is required.")
    

    def __str__(self):
        return f"{self.title} by {self.author}"