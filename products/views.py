from django.shortcuts import render
from .models import Product
from django.http.response import Http404
from django.urls import reverse
# Create your views here.

temp_data = [
    {"id": 1, "name": "Pen", "price": 23.45, "stock": 34},
    {"id": 2, "name": "Pencil", "price": 5, "stock": 4},
    {"id": 3, "name": "Bottle", "price": 235, "stock": 3},
    {"id": 4, "name": "Cards", "price": 34, "stock": 65},
    {"id": 5, "name": "Paper", "price": 56, "stock": 76},
    {"id": 6, "name": "Foil", "price": 67, "stock": 21},
    {"id": 7, "name": "Tape", "price": 45, "stock": 0},
    {"id": 8, "name": "Erasers", "price": 23, "stock": 27},
    {"id": 9, "name": "Ruler", "price": 2.45, "stock": 60},

]
def product_list(request):
    # data = Product.objects.all()

    url = reverse("product_details", kwargs={"pk":7})

    print(url)
    return render(
        request,
        "products/product_list.html",
        {"products": temp_data}
    )

def product_details(request, pk):
    data = {}
    for t in temp_data:
        if t["id"] == pk:
            data = t
            break

    if not data:
        return Http404(f"Product with {pk} does not exist.")
    return render(
            request,
            "products/product_details.html",
            {"data": data}
        )