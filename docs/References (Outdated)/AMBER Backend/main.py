from flask import Flask, request, jsonify, make_response
import config

from modules import authManager
from modules import updateManager
from modules import infoManager

print(f"[Info] XML Welcomes you to the AMBER backend for bag.xml, made by Daphne Coemen!")
print(f"[Info] AMBER Backend, version 2.0.0, Python build and MySQL optimized.")

app = Flask(__name__)



# Authentication and miscellaneous function
@app.route('/setUID', methods=['GET'])
def regAVUD():
    uuid = request.args.get('uuid')
    return authManager.configureUniqueAppInfo(uuid)

@app.route('/update', methods=['GET'])
def checkForUpdates():
    version = request.args.get('v')
    amalgum = request.args.get('a')
    uniqueAppIdent = request.args.get('id')
    return updateManager.checkForUpdate(version, amalgum, uniqueAppIdent)


# the "all" pillars
@app.route('/total', methods=['GET'])
def outputTotal():
    uniqueAppID = request.args.get('id')
    amalgum = request.args.get('a')
    return infoManager.outputTotalContent(uniqueAppID, amalgum)

if __name__ == '__main__':
    app.run(port=config.PORT, host="0.0.0.0", debug=False)
    print(f"[Core] Shutdown sequence completed.")