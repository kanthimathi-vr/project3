

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from .models import Author, Category, Book
from .forms import BookForm

def home(request):
    return render(request, 'bookstore/home.html')

def author_list(request):
    authors = Author.objects.all()
    return render(request, 'bookstore/author_list.html', {'authors': authors})

def author_detail(request, author_id):
    author = get_object_or_404(Author, pk=author_id)
    books = author.books.all()
    return render(request, 'bookstore/author_detail.html', {'author': author, 'books': books})

def category_list(request):
    cats = Category.objects.all()
    return render(request, 'bookstore/category_list.html', {'categories': cats})

def category_detail(request, category_id):
    cat = get_object_or_404(Category, pk=category_id)
    books = cat.books.all()
    return render(request, 'bookstore/category_detail.html', {'category': cat, 'books': books})

def book_list(request):
    books = Book.objects.select_related('author').prefetch_related('categories').all()
    return render(request, 'bookstore/book_list.html', {'books': books})

def book_detail(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    return render(request, 'bookstore/book_detail.html', {'book': book})

def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'bookstore/book_form.html', {'form': form, 'action': 'Add'})

def book_update(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book_detail', book_id=book.id)
    else:
        form = BookForm(instance=book)
    return render(request, 'bookstore/book_form.html', {'form': form, 'action': 'Edit'})

def book_delete(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    if request.method == 'POST':
        book.delete()
        return redirect('book_list')
    return render(request, 'bookstore/book_confirm_delete.html', {'book': book})