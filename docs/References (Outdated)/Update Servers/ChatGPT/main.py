from flask import Flask, request, jsonify, make_response
import config

print(f"[Info] ChatGPT Update server active. XML welcomes you to it aswell")

app = Flask(__name__)

@app.route('/update', methods=['GET'])
def UDHandle():
    version = request.args.get('v')
    print(f"version {version}")
    
    if version in ["1.0.2", "1.0.2-openrouter"]:
        response = {
            'outdated': False,
            'message': "You're running the newest version"
        }
    else:
        response = {
            'outdated': True,
            'message': "v1.0.2 is out now, fixing image generation and zooming onto images while also bringing minor visual tweaks. Please update."
        }

    return jsonify(response)



if __name__ == '__main__':
    app.run(port=config.PORT, host="0.0.0.0", debug=False)
    print(f"[Core] Shutdown sequence completed.")
