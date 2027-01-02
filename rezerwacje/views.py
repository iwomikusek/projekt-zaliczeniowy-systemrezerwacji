from urllib import request

from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import BiznesForm
from .models import Biznes

def home(request):
    return render(request, "rezerwacje/home.html", {
        "title": "System Rezerwacji",
        "Biznesy": Biznes.objects.all(),
        "kategorie": Biznes.Kategoria,})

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
    form = BiznesForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        biznes = form.save(commit=False)
        biznes.owner = request.user
        biznes.save()
        return redirect("home")
    return render(request, "uzytkownik/biznes.html")

@login_required(login_url="login")
def mbiznesy(request):
    return render(request, "rezerwacje/moje_biznesy.html")

@login_required(login_url="login")
def mrezerwacje(request):
    return render(request, "rezerwacje/moje_rezerwacje.html")

@login_required(login_url="login")
def polubione(request):
    context = {"Biznesy": request.user.polubione.all()}
    return render(request, "rezerwacje/polubione.html", context)

@login_required(login_url="login")
def polub(request, pk):
    if request.method == "POST":
        firma = get_object_or_404(Biznes, pk=pk)
        if request.user in firma.liked.all():
            firma.liked.remove(request.user)
        else:
            firma.liked.add(request.user)
    return redirect(request.META.get("HTTP_REFERER") or "home")


def search(request):
    query = request.GET.get("q", "")
    matching = (Biznes.objects.filter(nazwa__icontains=query)
                | Biznes.objects.filter(kategoria__icontains=query))
    podobne = Biznes.objects.filter(
        kategoria__in=[biznes.kategoria for biznes in matching]).exclude(pk__in=matching)
    return render(request, "rezerwacje/search_results.html", {"q": query, "matching": matching, "podobne": podobne})


@login_required(login_url="login")
def kategoria(request, slug):
    return render(request, "rezerwacje/kategoria_search.html", {
        "category_name": dict(Biznes.Kategoria).get(slug, slug),
        "biznesy": Biznes.objects.filter(kategoria=slug)})

@login_required(login_url="login")
def firmredirect(request, pk):
    return render(request, "rezerwacje/firma_redirect.html", 
                  {"biznes": get_object_or_404(Biznes, pk=pk)})

