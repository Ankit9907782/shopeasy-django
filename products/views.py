from django.shortcuts import render, redirect
from django.http.response import JsonResponse
from .models import Product
from django.http.response import Http404
from django.urls import reverse
from django.http.request import HttpRequest
from django.views.decorators.http import require_GET, require_POST, require_http_methods
import json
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
# from django.views.decorators.csrf import csrf_exempt

# @csrf_exempt

from django.views.decorators.csrf import ensure_csrf_cookie

@ensure_csrf_cookie
def get_csrf_token(request):
    return JsonResponse({
        "message": "CSRF cookie set"
    })

@require_http_methods(["GET", "POST"])
def product_list(request: HttpRequest):
    if request.method == "POST":
        # TODO: add a temp data to the temp_data list
        # but this data should be coming from POST JSON body.
        body = json.loads(request.body)
        last_data = temp_data[-1]

        temp_data.append({
            "id": last_data["id"] + 1,
            "name": body["name"],
            "price": body["price"],
            "stock": body["stock"]
            })
        return JsonResponse(
        {
            "message": f"Product added successfully",
            "status code": 201
        })
    data = []
    max_price: str = request.GET.get("max_price")

    if max_price:
        data = [
            product
            for product in temp_data
            if product["price"] <= float(max_price)
        ]
    else:
        data = temp_data
    return render(
        request,
        "products/product_list.html",
        {"products": data}
    )

def product_details(request, pk):
    try:
        qs = Product.objects.get(pk = pk)
    except Product.DoesNotExist:
        raise Http404("Page not found")
    # data = {}
    # for t in temp_data:
    #     if t["id"] == pk:
    #         data = t
    #         break

    # if not data:
    #     raise Http404(f"Product with ID {pk} is not found")
    return render(
            request,
            "products/product_details.html",
            # {"data": data}
            {"data": qs}

        )


def product_json(request, pk):
    data = {}

    for t in temp_data:
        if t["id"] == pk:
            data = t
            break

    if not data:
        return JsonResponse(
            {
                "error": f"Product with ID '{pk}' is not exist",
                "status code": 404
            })
    return JsonResponse({
        "id": data["id"],
        "name": data["name"],
        "price": data["price"],
        "stock": data["stock"],

    })

def search_product(request):
    search_name = request.GET.get("q")
    # data = {}
    for t in temp_data:
        if t["name"] == search_name:
            return render(
                request,
                "products/product_details.html",
                {"data": t}
            )

    # return render(
    #     request,
    #     "products/product_details.html",
    #     {"data": data}
    # )

