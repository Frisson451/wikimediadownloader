import requests
from bs4 import BeautifulSoup
import time
from pathlib import Path
import functions.readwrite as readwrite
import functions.RF as request_function

target_url = "https://commons.wikimedia.org/w/api.php"
url_args = {
    'action':'query',
    'pageid':'29758',
    'format':'json',
    'list':'images',
    'srsearch':'claude monet'
}
header ={"USER_AGENT":"Morristaylor451@gmail.com"}
#---------------------------#



try:
    request = request_function(target_url, url_args, header)
    request
    print(request.status_code)
except Exception as e:
    print('failed request')