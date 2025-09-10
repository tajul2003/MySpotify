from django.shortcuts import render
from .models import Song

def song_list(request):
    query = request.GET.get('q')  # search query পাবে
    if query:
        songs = Song.objects.filter(title__icontains=query)  # title-এ search
    else:
        songs = Song.objects.all()
    return render(request, "songs/song_list.html", {"songs": songs, "query": query})
