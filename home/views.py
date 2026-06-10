from django.http import HttpResponse

def home(request):
    return HttpResponse(
        "<h1>Welcome Stephy!</h1><h2>My First Django Website 🚀</h2>"
    )