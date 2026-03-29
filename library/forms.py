from django import forms
from .models import Book, IssueBook
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__'
        
        
class IssueBookForm(forms.ModelForm):
    class Meta:
        model = IssueBook
        fields = ['book']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['book'].queryset = Book.objects.filter(available_copies__gt=0)