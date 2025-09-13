import requests

def fetch_lyrics(artists, title):
    """
    Get lyrics from Seeds Lyrics API. Returns empty string if song not found
    """
    url = f'https://api.lyrics.ovh/v1/{artists}/{title}'
    response = requests.get(url)
    if response.status_code != 200:
        return 'No Lyrics!'
    data = response.json()
    return data['lyrics']

'''
If main is a method that gets run only if you are working on 
the terminal with the file itself. TO see the behaviour of the file on the terminal, we must include a print statement, otherwise we will not see an output.
If we call this method in an external ile (a notebook), this if name is not called.
'''
if __name__ == '__main__':
    print(fetch_lyrics("The Beatles", "Come Togheter"))