from django import forms
from .models import Biznes

class BiznesForm (forms.ModelForm):
    class Meta:
        model = Biznes
        fields = ["nazwa", "adres", "telefon", "kategoria", "opis"]