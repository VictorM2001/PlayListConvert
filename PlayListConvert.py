import yt_dlp

def descargar_playlist_mp3(url_playlist):
    opciones = {
        'format': 'bestaudio/best',
        'ignoreerrors': True,
        'retries': 3,
        'fragment_retries': 3,
        'noplaylist': False,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': '%(playlist_title)s/%(playlist_index)03d - %(title)s.%(ext)s',
    }

    with yt_dlp.YoutubeDL(opciones) as ydl:
        ydl.download([url_playlist])

if __name__ == "__main__":
    url = input("Ingresa la URL de la playlist de YouTube: ")
    descargar_playlist_mp3(url)
