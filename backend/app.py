from flask import Flask, request, jsonify, Response
from simplifier import Simplifier
from sms_gateway import SmsGateway
from db import init_db, save_interaction

app = Flask(__name__)
simplifier = Simplifier()
sms = SmsGateway()
init_db()

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status':'ok'})

@app.route('/simplify', methods=['POST'])
def simplify():
    payload = request.json or {}
    text = payload.get('text', '')
    lang = payload.get('lang', 'en')
    user_id = payload.get('user_id')
    if not text:
        return jsonify({'error': 'text required'}), 400
    simple_text = simplifier.simplify(text, lang=lang)
    save_interaction(user_id, text, simple_text, channel='api')
    return jsonify({'original': text, 'simplified': simple_text})

@app.route('/send_sms', methods=['POST'])
def send_sms():
    payload = request.json or {}
    phone = payload.get('phone')
    text = payload.get('text')
    lang = payload.get('lang', 'en')
    if not phone or not text:
        return jsonify({'error':'phone and text required'}), 400
    simple_text = simplifier.simplify(text, lang=lang)
    sid = sms.send_sms(phone, simple_text, lang=lang)
    save_interaction(phone, text, simple_text, channel='sms')
    return jsonify({'sid': sid, 'simplified': simple_text})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
