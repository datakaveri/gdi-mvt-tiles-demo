from flask import Flask
from flask import render_template
from flask import abort
import requests
from requests import (
    RequestException,
    HTTPError,
    Timeout,
    ConnectionError,
    TooManyRedirects,
    JSONDecodeError,
)

app = Flask(__name__)

CLIENT_ID = ""
CLIENT_SECRET = ""

GDI_DX_TOKEN_URL = "https://dx.geospatial.org.in/auth/v1/token"
GDI_RESOURCE_SERVER_URL = "geoserver.dx.geospatial.org.in"


@app.route("/")
def show_map():
    # get open token since all resources are open

    if not CLIENT_ID or not CLIENT_SECRET:
        return "Client ID and Client secret must be added"

    body = {
        "itemId": GDI_RESOURCE_SERVER_URL,
        "itemType": "resource_server",
        "role": "consumer",
    }
    try:
        r = requests.post(
            GDI_DX_TOKEN_URL,
            json=body,
            headers={"clientId": CLIENT_ID, "clientSecret": CLIENT_SECRET},
        )

        r.raise_for_status()

        resp = r.json()
        token = resp["results"]["accessToken"]

        return render_template("index.html", token=token)
    except HTTPError as e:
        print("Encountered HTTP Error" + e.response.text)
        abort(500)
    except (
        RequestException,
        Timeout,
        ConnectionError,
        TooManyRedirects,
        JSONDecodeError,
    ) as e:
        raise (e)
