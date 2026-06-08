from django.db import models


class KursAriza(models.Model):
        YONALISH_CHOICES = [
            ("back", "backend"),
            ("front", "frontend"),
            ("mobile", "mobil dasturlash"),
        ]

        full_name = models.CharField(max_length=100)
        phone_no = models.CharField(max_length=20)
        age = models.PositiveIntegerField()

        direction = models.CharField(max_length=20, choices=YONALISH_CHOICES)

        have_experiment = models.BooleanField(default=False)
        addition = models.TextField(blank=True)
        yuborilgan_sana = models.DateTimeField(auto_now_add=True)

        def __str__(self):
            return f"{self.full_name} - {self.direction}"
