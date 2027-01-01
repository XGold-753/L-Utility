#yea...
from flask import Flask, request, jsonify, make_response
import mysql.connector
import config
import json

def retrieveEverything(code, amalgumOfNewestVer, id):
    cnx = mysql.connector.connect(user=config.USERNAME, password=config.PASSWORD,host=config.DBHOST,database=config.DATABASE)
    cursor = cnx.cursor(buffered=True)

    print(f"[Admin] Data called, checking for permissions.")
    
    cursor.execute("SELECT * FROM admin_table WHERE adminSecret = %s AND id = %s", (code, id))
    row = cursor.fetchone()

    if row is None:
        print(f"[Admin] Search went negative, admin account doesnt exist, stopping!")
        response = {
            "update": 1,
            "kill": 1,
            "outdateHead": "Error",
            "text": "An error occured"
        }
        return jsonify(response)
    else:
        cursor.execute("SELECT * FROM versionregister WHERE amalgumHash = %s",(amalgumOfNewestVer,))
        row = cursor.fetchone()

        if row is None:
            response = {
            "update": 1,
            "kill": 1,
            "outdateHead": "Invalid",
            "text": "An error occured"
            }
            return jsonify(response)
        else:
            print(f"[Admin] Successfully authenticated. Giving data.")


    return None