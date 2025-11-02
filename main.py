import requests
from send_email import send_email



api_key = 'bc3ddc96ae5c49fca3ccf459660d7aad'
url = ("https://newsapiorg/v2/everything?"
       "q=tesla&"
       "from=2025-10-01&sortBy=publishedAt&"
       "apiKey=bc3ddc96ae5c49fca3ccf459660d7aad&"
       "language=en")

# Make request.
request = requests.get(url)

# Dict with data
content = request.json()


# Access article titles and description
body = ""
for article in content["articles"][:20]:
    if article["title"] is not None:
        body = (body + article["title"] + '\n' + article["description"] + '\n'
                + article["description"] + "\n"
                + article["url"] + 2*'\n')


body = body.encode("utf-8")
email = send_email(body)