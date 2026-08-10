from django.shortcuts import render
from django.http import HttpResponse , JsonResponse
from django.views.decorators.cache import cache_page
from django.core.cache import cache
import time
from .tasks import send_email
import requests
def send_mail(request):
    send_email.delay()
    return HttpResponse('<h1> Done Sending</h1>')
@cache_page(60)
def test(request):
    response = requests.get("https://e6f2b441-a72a-4e04-ba80-fa2be3d0c6ef.mock.pstmn.io/test/delay/5")
    return JsonResponse(response.json())