def readwrite(path_to, mode, text):
    try:
        with open(path_to, mode ) as f:
            f.write(text)
    except:
        print("error with readwrite function")