from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse

from .models import Product
from .forms import ProductForm
from .tasks import check_price


def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm()
    return render(request, "add_product.html", {"form": form})


def product_list(request):
    products = Product.objects.all()
    return render(request, "product_list.html", {"products": products})


def check_price_view(request, product_id):
    check_price.delay(product_id)
    return JsonResponse({"status": "price check started"})
