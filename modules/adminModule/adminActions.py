#yea...
from flask import Flask, request, jsonify, make_response
import mysql.connector
import config
import json

def retrieveEverything(code, amalgumOfNewestVer, id):
    cnx = mysql.connector.connect(user=config.USERNAME, password=config.PASSWORD,host=config.DBHOST,database=config.DATABASE)
    cursor = cnx.cursor(buffered=True)

    print(f"[Admin] Data called, checking for permissions.")
    
    cursor.execute("SELECT * FROM admin_table WHERE adminSecret = %s AND clientType = %s", (version, integType))
    row = cursor.fetchone()
    return None