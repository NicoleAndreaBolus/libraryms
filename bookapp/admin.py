from django.contrib import admin
from .models import BookRecord

admin.site.register(BookRecord)


class BookRecordAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_date', 'isbn', 'genre', 'date_added')
    search_fields = ('title', 'author', 'isbn', 'genre')
    list_filter = ('published_date', 'genre')


