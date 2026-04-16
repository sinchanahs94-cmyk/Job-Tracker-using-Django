from django.db import models


class Job(models.Model):
    company_name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)

    STATUS_CHOICES = [
        ("Applied", "Applied"),
        ("Interview", "Interview"),
        ("Selected", "Selected"),
        ("Rejected", "Rejected"),
    ]

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Applied")
    applied_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.company_name
