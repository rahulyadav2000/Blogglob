from django.shortcuts import render


def loggout(request):
    return render(request, "registration/logged_out.html")
