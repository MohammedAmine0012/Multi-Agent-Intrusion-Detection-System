from flask import Flask, request, render_template_string
from datetime import datetime

app = Flask(__name__)
alerts = []

HTML = '''
<!doctype html>
<title>IDS Orchestrator - Alertes</title>
<h2>Alertes reçues</h2>
<table border=1>
<tr><th>Horodatage</th><th>Protocole</th><th>Message</th><th>Probabilité</th></tr>
{% for alert in alerts %}
<tr>
  <td>{{ alert['timestamp'] }}</td>
  <td>{{ alert['protocol'] }}</td>
  <td>{{ alert['message'] }}</td>
  <td>{{ alert['proba'] }}</td>
</tr>
{% endfor %}
</table>
'''

@app.route('/')
def index():
    return render_template_string(HTML, alerts=alerts[::-1])

@app.route('/alert', methods=['POST'])
def receive_alert():
    data = request.json
    alert = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'protocol': data.get('protocol', 'N/A'),
        'message': data.get('message', ''),
        'proba': data.get('proba', '')
    }
    alerts.append(alert)
    return {'status': 'ok'}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True) 