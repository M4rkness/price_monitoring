import os
import re
import requests
from lxml import html
from bs4 import BeautifulSoup

from celery import shared_task

from .get_ozon_info import getting_info
from .models import Product, PriceHistory

from datetime import datetime
from decimal import Decimal

from django.conf import settings
from django.db import connection


@shared_task
def check_price(product_id):
    product = Product.objects.get(id=product_id)
    
    response = getting_info(product.url)

    if response.status_code == 200:
        
        # with open("html.html", "r", encoding="utf-8") as file:
        #     html_content = file.read()
        tree = html.fromstring(response.content)
        
        price_elements = tree.xpath("//div[@data-widget='webPrice']//span")
        
        
        if price_elements:
    
            try:
                raw_text = price_elements[0].text_content()
                clean_text = re.sub(r"[^\d.,]", "", raw_text)
                price = Decimal(clean_text.replace(",", "."))

                PriceHistory.objects.create(
                    product=product,
                    price=price,
                    checked_at=datetime.now()
                )
                product.last_price = price
                product.save()
                
            except Exception as e:
                print(f"Ошибка парсинга цены: {e}")


# @shared_task
# def run_price_checks():
#     for product in Product.objects.all():
#         print(product.name)
#         check_price.delay(product.id)



@shared_task
def run_price_checks():
    print("--- Products from ORM ---")
    products = Product.objects.all()

    for product in products:
        check_price.delay(product.id)