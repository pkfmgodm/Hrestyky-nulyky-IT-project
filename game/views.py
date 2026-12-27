from django.shortcuts import redirect, render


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
