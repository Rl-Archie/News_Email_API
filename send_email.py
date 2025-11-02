import smtplib, ssl

# To recognize the sender and receivers gmails.
def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    username = "tadipartyshabd@gmail.com"
    password = "fryfyjfeftedmeoy"

    receiver = "t.gurucharandas@gmail.com"
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)