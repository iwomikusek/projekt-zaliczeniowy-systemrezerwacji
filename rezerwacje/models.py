from django.db import models
from django.conf import settings

class Biznes(models.Model):
    Kategoria = [
        ("fryzjer", "Fryzjer"),
        ("barber", "Barber"),
        ("kosmetyczka", "Kosmetyczka"),
        ("masaz", "Masaz"),
        ("dentysta", "Dentysta"),
        ("trener", "Trener"),
        ("inne", "Inne"),
    ]
    
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    nazwa = models.CharField()
    adres = models.CharField()
    telefon = models.CharField()
    kategoria = models.CharField(choices=Kategoria)
    opis = models.TextField()
    liked = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="polubione", blank=True)

    def __str__(self):
        return self.nazwa