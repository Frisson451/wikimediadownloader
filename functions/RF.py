import requests

def request_function(url, params, headers): 
    try: 
        response = requests.get(url, params, headers)
        return(response.json)
    except: 
        print("Error with request function")