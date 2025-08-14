from django.shortcuts import render, redirect
from .models import URL
import random, string

def home(request):
    return render(request, 'shortener/home.html')
def shorten_url(request):
    if request.method == 'POST':
        long_url = request.POST.get('long_url', '').strip()  # remove spaces
        if not long_url.startswith(('http://', 'https://')):
            long_url = 'https://' + long_url  # ensure absolute URL
        short_code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
        URL.objects.create(long_url=long_url, short_code=short_code)
        short_url = request.build_absolute_uri(f'/{short_code}')
        return render(request, 'shortener/home.html', {'short_url': short_url})

def redirect_url(request, code):
    try:
        url = URL.objects.get(short_code=code)
        long_url = url.long_url.strip()
        if not long_url.startswith(('http://', 'https://')):
            long_url = 'https://' + long_url
        return redirect(long_url)
    except URL.DoesNotExist:
        return render(request, 'shortener/404.html')
