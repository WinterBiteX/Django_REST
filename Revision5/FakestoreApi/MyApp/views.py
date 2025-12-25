from django.shortcuts import render
import requests



def home(request):
    api_url = 'https://fakestoreapi.com/products'
    data = requests.get(api_url)

    if data.status_code == 200:
        products = data.json()
    else:
        products = []

    return render(request,"index.html",{'products':products})

# Create your views here.
