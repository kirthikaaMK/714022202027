from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import redirect
from django.http import HttpResponse
from .models import ShortURL
from .serializers import ShortURLSerializer
from django.http import JsonResponse
from django.shortcuts import render
def home(request):
    return render(request, "home.html")


@api_view(["POST"])
def create_short_url(request):
    serializer = ShortURLSerializer(data=request.data)
    if serializer.is_valid():
        short_url = serializer.save()
        return Response({"shortcode": short_url.shortcode, "expiry": short_url.expiry})
    return Response(serializer.errors, status=400)

@api_view(["GET"])
def url_stats(request, code):
    try:
        short_url = ShortURL.objects.get(shortcode=code)
        return Response({
            "original_url": short_url.original_url,
            "expiry": short_url.expiry,
            "is_valid": short_url.is_valid()
        })
    except ShortURL.DoesNotExist:
        return Response({"error": "Not found"}, status=404)

def redirect_short_url(request, code):
    try:
        short_url = ShortURL.objects.get(shortcode=code)
        if short_url.is_valid():
            return redirect(short_url.original_url)
        return HttpResponse("This URL has expired.", status=410)
    except ShortURL.DoesNotExist:
        return HttpResponse("Short URL not found.", status=404)
