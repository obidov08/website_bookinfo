from django.contrib import admin
from django.contrib.admin import ModelAdmin
from .models import Author, Category, Book, Comment


@admin.register(Book)
class BookAdmin(ModelAdmin):
    list_display = ['title', 'author', 'category', 'created_at']
    list_filter = ['category', 'language']
    search_fields = ['title', 'author__name']

@admin.register(Author)
class AuthorAdmin(ModelAdmin):
    list_display = ['name', 'books_count']
    search_fields = ['name']

    def books_count(self, obj):
        """Kitoblar sonini ko'rsatish"""
        return obj.book_set.count()
    books_count.short_description = 'Kitoblar soni'

@admin.register(Comment)
class CommentAdmin(ModelAdmin):
    list_display = ['name', 'book', 'created_at']
    list_filter = ['created_at']

@admin.register(Category)
class CategoryAdmin(ModelAdmin):
    list_display = ['name', 'books_count']
    search_fields = ['name']

    def books_count(self, obj):
        """Kitoblar sonini ko'rsatish"""
        return obj.book_set.count()
    books_count.short_description = 'Kitoblar soni'