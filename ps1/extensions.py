var = (input("File name: ")).lower()
if ".gif" in var:
    print("image/gif")
elif ".jpg" in var:
    print("image/jpg")
elif ".jpeg" in var:
    print("image/jpeg")
elif ".png" in var:
    print("image/png")
elif ".pdf" in var:
    print("application/pdf")
elif ".txt" in var:
    print("text/plain")
elif ".zip" in var:
    print("application/zip")
else:
    print("application/octet-stream")
