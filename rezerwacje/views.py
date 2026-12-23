from urllib import request

from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required

def home(request):

    context = {
        "title": "System Rezerwacji"
    }
    return render(
        request,
        "rezerwacje/home.html",
        context, 
    )

def register(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        imie, _, nazwisko = request.POST.get("imie").partition(" ")
        user = form.save()
        user.first_name = imie
        user.last_name = nazwisko
        user.save()
        login(request, user)
        return redirect("home")
    return render(request, "uzytkownik/register.html", {"form": form, "register": True})


@login_required(login_url='login')
def biznes(request):
    return render(request, "uzytkownik/biznes.html")