from django.shortcuts import render, redirect
from .models import Book, IssueBook
from .forms import BookForm, IssueBookForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import user_passes_test
from datetime import date
from django.db.models import Q,Count
from .forms import SignupForm
from django.contrib.auth import login

def signup(request):
    form = SignupForm()

    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)   
            return redirect('/')

    return render(request, 'signup.html', {'form': form})

def home(request):
    books = Book.objects.all()
    return render(request, 'home.html', {'books': books})

def is_admin(user):
    return user.is_staff

@user_passes_test(is_admin)
@login_required
def add_book(request):
    form = BookForm()

    if request.method == 'POST':
        form = BookForm(request.POST)   # ✅ correct

        if form.is_valid():
            form.save()
            return redirect('/')

    return render(request, 'add_book.html', {'form': form})

def dashboard(request):
    total_books = Book.objects.count()
    issued_books = IssueBook.objects.filter(return_date__isnull=True).count()
    returned_books = IssueBook.objects.filter(return_date__isnull=False).count()
    available_books = Book.objects.aggregate(total=Count('available_copies'))['total']

    context = {
        'total_books': total_books,
        'issued_books': issued_books,
        'returned_books': returned_books,
        'available_books': available_books,
    }

    return render(request, 'dashboard.html', context)


def home(request):
    query = request.GET.get('q')
    books = Book.objects.all()

    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query)
        )

    return render(request, 'home.html', {'books': books})

# ISSUE BOOK
@login_required
def issue_book(request):
    form = IssueBookForm()
    if request.method == 'POST':
        form = IssueBookForm(request.POST)

        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user

            # CHECK STOCK HERE
            if obj.book.available_copies > 0:
                obj.save()

                obj.book.available_copies -= 1
                obj.book.save()

                return redirect('/')
            else:
                return render(request, 'issue_book.html', {
                    'form': form,
                    'error': 'Book is Out of Stock'
                })
            return redirect('/')
    return render(request, 'issue_book.html', {'form': form})


# RETURN BOOK + FINE
@login_required
def return_book(request, id):
    issue = IssueBook.objects.get(id=id)
    issue.return_date = date.today()
    issue.fine = issue.calculate_fine()
    issue.save()

    # increase copies
    issue.book.available_copies += 1
    issue.book.save()

    return redirect('/mybooks/')


# MY BOOKS
@login_required
def my_books(request):
    books = IssueBook.objects.filter(user=request.user)
    return render(request, 'my_books.html', {'books': books})