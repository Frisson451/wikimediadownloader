import requests 
from bs4 import BeautifulSoup
import time
from pathlib import Path
##https://en.wikipedia.org/w/rest.php/v1/page/Main_Page/history
#r_url = 'https://en.wikipedia.org/wiki/List_of_paintings_by_Claude_Monet'
r_url = 'https://commons.wikimedia.org/w/api.php'
url_arg = '/w/api.php?action=query&list=search'
header = {'user-agent':'morristaylor451@gmail.com'}


params = {
    'action': 'query',           # Query action
    'pageid': '29758',
    'format': 'json',            # Response format
    'list': 'search',            # Search for pages/files
    'srsearch': 'Claude Monet',  # Search term

}

try:
    responce = requests.get(r_url, params, headers= header)
except:
    print('406')

res_text = responce.text


try: 
    with open('rawhtml.json', 'w') as f:
        f.write(responce.text)
except:
    print('error on line 14')

soup = BeautifulSoup(markup=res_text)
all_links = soup.find_all('href')

try:
    with open('output.py', 'w') as f:
        f.write(str(all_links))
except:
    print('could not write')

# links = []
# for link in links: 

params = {
    'action': 'query',
    'format': 'json',
    'prop': 'images|imageinfo',  # Request image information
    'pageids': '29758',          # Your page ID here
    'iiprop': 'url|size',        # Get image URL and size information
    'iiurlwidth': '800',         # Request thumbnails of 800px width
}

try:
    responce = requests.get(r_url, params, headers= header)
except:
    print('error on line 47')

try: 
    with open('json2.json', 'w') as f:
        f.write(responce.text)
except:
    print('error on line 14')
