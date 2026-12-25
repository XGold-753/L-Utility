from flask import Flask, request, jsonify, make_response
import config

print(f"[Info] DClassic Update server active. XML welcomes you to it aswell")

app = Flask(__name__)

@app.route('/update', methods=['GET'])
def UDHandle():
    version = request.args.get('v')
    print(f"version {version}")
    if version == "0.9.1":
        response = {
            'outdated': False,
            'message': "No new updates are available. You're good to go"
        }
        return jsonify(response)
    
    elif version != "0.9.1":
        response = {
            'outdated': False,
            'message': "v0.9.1 is out now, bringing a lot of new refinements with it, please update!"
        }
        return jsonify(response)


if __name__ == '__main__':
    app.run(port=config.PORT, host="0.0.0.0", debug=False)
    print(f"[Core] Shutdown sequence completed.")
