from django.shortcuts import render

from .models import Game

def index(request):
    return render(request, "index.html")


def rules(request):
    return render(request, "rules.html")


def play_game(request):
    return render(request, "play_game.html")


def stats(request):
    return render(request, "stats.html")


def about(request):
    return render(request, "about.html")
