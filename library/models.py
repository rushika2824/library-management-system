from django.db import models
from django.contrib.auth.models import User
from datetime import date

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    isbn = models.CharField(max_length=20)
    available_copies = models.IntegerField()

    def __str__(self):
        return self.title


class IssueBook(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    issue_date = models.DateField(auto_now_add=True)
    return_date = models.DateField(null=True, blank=True)
    fine = models.IntegerField(default=0)

    def calculate_fine(self):
        if self.return_date:
            delay = (self.return_date - self.issue_date).days - 7
            if delay > 0:
                return delay * 10   # ₹10 per day
        return 0