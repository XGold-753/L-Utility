from flask import Flask, request, jsonify, make_response
import config


from modules import updateManager
from modules.amberModule import amberManager

print(f"[Info] Universal XML AppServices CSS v1.0a")
print(f"[Info] ::bag.xml. :: 2025-2027")

app = Flask(__name__)

@app.route('/update', methods=['GET'])
def UDHandleRouter():
    ver_param = request.args.get('v')
    type_param = request.args.get('client')

    a1_parameter = request.args.get('a') # additional parameters that can be set by the individual apps
    b2_parameter = request.args.get('b')
    c3_parameter = request.args.get('c')

    return updateManager.UDHandleCheck(ver_param, type_param, a1_parameter, b2_parameter, c3_parameter)
    

# amber specific
@app.route('/amber/object', methods=['GET'])
def XMLAmberRouter():
    ver_param = request.args.get('v')
    type_param = request.args.get('client')

    a1_parameter = request.args.get('a') # additional parameters that can be set by the individual apps
    b2_parameter = request.args.get('b')
    c3_parameter = request.args.get('c')

    return amberManager.XMLAmberRetrieval(ver_param, type_param, a1_parameter, b2_parameter, c3_parameter)

@app.route('/amber/setUID', methods=['GET'])
def initiateAppID():
    b2_parameter = request.args.get('uuid')
    print(f"[Test] UUID {b2_parameter} XML")
    return None
    
if __name__ == '__main__':
    app.run(port=config.PORT, host="0.0.0.0", debug=False)
    print(f"[Core] Shutdown sequence completed.")