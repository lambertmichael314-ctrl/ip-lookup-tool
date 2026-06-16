import os
import sys
import requests
import webbrowser
from threading import Timer
from flask import Flask, render_template, request, jsonify

VERSION = "1.0.0"

if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
    template_folder = os.path.join(base_path, 'templates')
    static_folder = os.path.join(base_path, 'static')
    app = Flask(__name__, template_folder=template_folder, static_folder=static_folder)
else:
    app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', version=VERSION)

@app.route('/lookup', methods=['POST'])
def lookup():
    ip_or_domain = request.json.get('target', '')
    
    # Using ip-api.com (Free for development, no API key needed)
    api_url = f"http://ip-api.com/json/{ip_or_domain}?fields=status,message,country,regionName,city,zip,lat,lon,timezone,isp,org,as,query"
    
    try:
        response = requests.get(api_url, timeout=5)
        data = response.json()
        
        if data.get('status') == 'fail':
            return jsonify({"success": False, "message": data.get('message')}), 400
            
        return jsonify({"success": True, "data": data})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

def open_browser():
    webbrowser.open_new('http://127.0.0.1:5004/')

if __name__ == '__main__':
    Timer(1, open_browser).start()
    app.run(host='127.0.0.1', port=5004, debug=False)
