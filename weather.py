from flask import Flask, request, jsonify
import requests
import json

app = Flask(__name__)

@app.route('/weather', methods=['GET'])
def get_weather():
    city = request.args.get('city', 'pune')
    url = "https://open-weather13.p.rapidapi.com/city"
    querystring = {"city": city, "lang": "EN"}
    headers = {
        "x-rapidapi-key": "0d6f090d31msh7c271f2078d1839p1872f4jsncf12481e6b69",
        "x-rapidapi-host": "open-weather13.p.rapidapi.com"
    }
    response = requests.get(url, headers=headers, params=querystring)
    return jsonify(response.json())

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
