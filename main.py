import requests, json
from flask import Flask, Response
from collections import OrderedDict
from datetime import datetime, timezone

app = Flask(__name__)

@app.route('/')
def home():
        return{
        "message":"Nothing here! Go to /me"
    }
@app.route('/me')
def my_profile():
    current_time = datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00', 'Z')
    cat_fact, cat_fact_error = None, None

    try:
        response = requests.get("https://catfact.ninja/fact", timeout=5)
        if response.status_code == 200:
            data = response.json()
            cat_fact = data.get('fact', 'No fact available right now.')
        else:
            cat_fact = "There is an error from our cat fact server"
    except requests.exceptions.Timeout:
        cat_fact = "Cat fact service took too long to respond"
    except requests.exceptions.RequestException as e:
        cat_fact = "Could not fetch cat fact at the moment"

    data = OrderedDict()
    data ['status'] = "success"
    data ['user'] = {
            "email": "godswillodjesawha@gmail.com",
            "name": "God'swill Odjesawha",
            "stack": "Python/Django"
        }
    data ['timestamp'] = current_time
    data ['fact'] = cat_fact
    json_data = json.dumps(data, indent=2, ensure_ascii=False)
    return Response(json_data, mimetype="application/json")

if __name__ == '__main__':
    app.run(debug=True)
