from django.shortcuts import render

def home(request):

    context = {
        "title": "System Rezerwacji"
    }
    return render(
        request,
        "rezerwacje/home.html",
        context, 
    )