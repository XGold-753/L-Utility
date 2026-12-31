from flask import Flask, request, jsonify, make_response
import mysql.connector
import config
import bcrypt
import json

def UIDProcessing(target_uuid): #1
    print(f"[Auth Manager] New unregisted client, attempting to create UID profile")

    #dbconn
    cnx = mysql.connector.connect(user=config.USERNAME, password=config.PASSWORD,host=config.DBHOST,database=config.DATABASE)
    cursor = cnx.cursor(buffered=True)

    # existing
    try:
        cursor.execute(
            "SELECT uid, instantiator, id FROM amber_clients WHERE uid = %s LIMIT 1",
            (target_uuid,)   # the trailing comma makes this a tuple
        )
        is_row = cursor.fetchone()   # None if there's no match
    finally:
        cursor.close()
        cnx.close()

    if is_row:
        print("[Auth Manager] UID already registered")
        return {
            "code": "1",
            "data": {
                "currentSession": {
                    "uid": is_row[0],
                    "instantiator": is_row[1]
                }
            },
            "success": True,
            "message": "Client found."
        }





    response = {
        "code": "0",
        "data": {
            "currentSession": {
                "instantiator": "is_row[1]",
                "uid": "is_row[0]"
            }
        },
        "success": False,
        "message": "Error."
    }
    return response