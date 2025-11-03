from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Author(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Book(models.Model):
    LANGUAGE_CHOICE = [
        ('uz', "O'zbekcha"),
        ('ru', "Русский"),
        ('en', "English"),
    ]

    title = models.CharField(max_length=150)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='books/', blank=True, null=True)
    language = models.CharField(max_length=2, choices=LANGUAGE_CHOICE)
    rating = models.FloatField(default=4.8, help_text="1.0 dan 5.0 gacha")
    published_date = models.DateTimeField(auto_now_add=True)
    pages = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.author} - {self.category}"

    def get_language_display(self):
        return dict(self._meta.get_field('language').choices).get(self.language, self.language)

class Comment(models.Model):
    book = models.ForeignKey('Book', on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100, blank=True)  # Qo‘shildi
    text = models.TextField()  # "content" emas, "text"
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name or 'Anonim'} - {self.book.title}"

    # Avto ism
    def save(self, *args, **kwargs):
        if self.user and not self.name:
            self.name = self.user.get_full_name() or self.user.username
        super().save(*args, **kwargs)

