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
            "outdateHead": "Invalid Version",
            "text": "The version you're using does not exist."
        }
        return jsonify(response)
    else:
        print(f"[Admin] Complaet?")
    return None