from flask import Flask, request, jsonify, make_response
import config
import base64
import hashlib
import mysql.connector

def configureUniqueAppInfo(uuid):
    cnx = mysql.connector.connect(user=config.USERNAME, password=config.PASSWORD,host=config.DBHOST,database=config.DATABASE)
    print(f"[Registration] User with the UUID {uuid} is initiating a registration process.")

    sha256_hash = hashlib.sha256(uuid.encode()).digest()
    b64_hash = base64.urlsafe_b64encode(sha256_hash).decode('utf-8')[:24]

    # uuid check now, if it exists then do not proceed
    cursor = cnx.cursor()
    cursor.execute("SELECT COUNT(*) FROM uainstances WHERE uuid = %s", (uuid,))
    uuid_overlap = cursor.fetchone()[0]

    if uuid_overlap > 0:
        print("Error occured")
        response = {
        "code": "",
        "data": [],
        "success": False,
        "error": "An error occured. Please re-install the application and re-try an hour later."
        }
        return make_response(jsonify(response), 401)
    else:
        print("aaaaaa")
        print("creating appuser")
        print(f"[Registration] Filing database entry for a NEW APPLICATION USER (uuid {uuid}), with the new app identifier {b64_hash}")
        cursor.execute("INSERT INTO uainstances (uuid, appID) VALUES (%s, %s)", (uuid, b64_hash))
        cnx.commit()
        print(f"[Registration] User creation successful")
    response = {
        "code": "",
        "data": {
            "apUID": b64_hash,
            "ursprung": uuid,
        },
        "success": True,
        "error": ""
    }
    return jsonify(response)