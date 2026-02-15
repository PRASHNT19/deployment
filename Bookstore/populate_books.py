
from book_outlet.models import Book
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()


def populate():
    print("Starting population...")
    books_data = [
        {"title": "Harry Potter 1 – The Philosopher's Stone", "rating": 5,
            "author": "J.K. Rowling", "is_bestselling": True},
        {"title": "Lord of the Rings", "rating": 4,
            "author": "J.R.R. Tolkien", "is_bestselling": True},
        {"title": "My Story", "rating": 2, "author": "Max", "is_bestselling": False},
        {"title": "Some random book", "rating": 1,
            "author": "Random Dude", "is_bestselling": False},
    ]

    for data in books_data:
        book, created = Book.objects.get_or_create(
            title=data['title'],
            defaults={
                "rating": data['rating'],
                "author": data['author'],
                "is_bestselling": data['is_bestselling']
            }
        )
        if created:
            print(f"Created: {book}")
        else:
            print(f"Already exists: {book}")


if __name__ == '__main__':
    populate()
