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
        print("[Auth Manager] Client already registered, inheriting and restoring!")
        return {
            "code": "1",
            "data": {
                "currentSession": {
                    "uid": is_row[0],
                    "instantiator": is_row[1]
                }
            },
            "success": True,
            "message": "Authenticated."
        }


    #404 error
        instantiator = bcrypt.hashpw(
        target_uuid.encode("utf-8"), bcrypt.gensalt()
    ).decode("utf-8")   # store it as a normal string

    cnx.reconnect()
    cursor = cnx.cursor()

    try:
        cursor.execute(
            "INSERT INTO amber_clients (uid, instantiator) VALUES (%s, %s)",
            (target_uuid, instantiator)
        )
        cnx.commit() 
    finally:
        cursor.close()
        cnx.close()

    print("[Auth Manager] New client has been registered.")
    return {
        "code": "1",
        "data": {
            "currentSession": {
                "uid": target_uuid,
                "instantiator": instantiator
            }
        },
        "success": True,
        "message": "Success"
    }



    response = {
        "code": None,
        "data": {
            "currentSession": {
                "instantiator": None,
                "uid": None
            }
        },
        "success": False,
        "message": "Error."
    }
    return response