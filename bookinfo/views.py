from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login, logout
from django.contrib import messages
from django.db.models import Q
from .models import Book
from .forms import RegisterForm, LoginForm, CommentForm


def dashboard(request):
    category = request.GET.get('categoriya', 'all')
    sort_by = request.GET.get('sort', 'title')

    if category == 'uzbek':
        books = Book.objects.filter(language='uz')
    elif category == 'russian':
        books = Book.objects.filter(language='ru')
    elif category == 'english':
        books = Book.objects.filter(language='en')
    else:
        books = Book.objects.all()

    books = books.order_by(sort_by)

    context = {
        'books': books,
        'selected_category': category,
        'selected_sort': sort_by,
    }
    return render(request, 'bookinfo/index.html', context)


# views.py
def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    comments = book.comments.all()

    if request.method == 'POST':
        form = CommentForm(request.POST, user=request.user)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.book = book
            if request.user.is_authenticated:
                comment.user = request.user
            comment.save()
            messages.success(request, "Izohingiz qo'shildi!")
            return redirect('book_detail', pk=pk)
    else:
        form = CommentForm(user=request.user)

    return render(request, 'bookinfo/detail.html', {
        'book': book,
        'comments': comments,
        'form': form
    })
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Xush kelibsiz, {user.first_name or user.username}!")
            return redirect('login_user')
        else:
            print(form.errors)  
    else:
        form = RegisterForm()

    return render(request, 'bookinfo/register.html', {'form': form})

def login_user(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = form.cleaned_data['user']
            login(request, user)
            messages.success(request, f"Xush kelibsiz, {user.username}!")
            return redirect('home') 
        else:
            return render(request, 'bookinfo/login.html', {'form': form, 'is_register': False})
    else:
        form = LoginForm()
    
    return render(request, 'bookinfo/login.html', {'form': form, 'is_register': False})


def logout_user(request):
    logout(request)
    messages.success(request, "Muvaffaqiyatli chiqdingiz!")
    return redirect('login_user')

def reset_password_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        new_password = request.POST.get("new_password")

        try:
            user = User.objects.get(email=email)
            user.set_password(new_password)
            user.save()
            messages.success(request, "Parol muvaffaqiyatli yangilandi! Endi login qiling.")
            return redirect("login")
        except User.DoesNotExist:
            messages.error(request, "Bunday email tizimda topilmadi.")
    return render(request, "bookinfo/reset_password.html")


def search(request):
    query = request.GET.get('q', '')
    results = Book.objects.filter(
        Q(title__icontains=query) |
        Q(author__icontains=query) |
        Q(language__icontains=query)
    )

    return render(request, 'search_results.html', {'results': results, 'query': query})

