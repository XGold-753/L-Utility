from flask import Flask, request, jsonify, make_response
import config
import mysql.connector

def outputTotalContent(uniqueIdentifier, amalgum):
    print("a")
    # amal gum check
    cnx = mysql.connector.connect(user=config.USERNAME, password=config.PASSWORD,host=config.DBHOST,database=config.DATABASE)
    cursor = cnx.cursor(buffered=True)
    cursor.execute("SELECT * FROM versionregister WHERE amalgumHash = %s", (amalgum,))
    row = cursor.fetchone()

    if row is None:
        #no amalgum inn rows
        response = {
            "code": "",
            "data": {},
            "success": False,
            "error": "Amalgum hash mismatch, please re-install application, un-spoof version or disable any interfering proxies."
        }
        return jsonify(response)
# yay it works
    if row[3] == 1:
        response = {
            "code": "",
            "data": {},
            "success": False,
            "error": "Using outdated versions is not supported, please update MobileMali to its newest version."
        }
        return jsonify(response)

    # continue

    cursor.execute("SELECT uuid, appID FROM uainstances WHERE appID = %s", (uniqueIdentifier,))
    is_row = cursor.fetchone()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    cursor.execute("SELECT * FROM posts")
    posts = cursor.fetchall()

    cursor.execute("SELECT * FROM apps")
    apps = cursor.fetchall()

    response = {
        "code": "",
        "data": {
            "posts": [],
            "users": [],
            "apps": [],
            "currentSession": {
                "instantiator": is_row[1],
                "uid": is_row[0]
            }
        },
        "success": True,
        "message": ""
    }


    for row in apps:

        cursor.execute("SELECT * FROM users WHERE userID = %s", (row[6],))
        userinfo = cursor.fetchone()

        response["data"]["apps"].append({
            "appID": row[0],
            "name": row[1],
            "description": row[2],
            "date": row[3],
            "version": row[8],
            "itmlLink": row[4],
            "icon": row[5],
            "authorID": row[6],
            "author": {
                "userID": userinfo[0],
                "username": userinfo[1],
                "displayName": userinfo[2],
                "verified": userinfo[4],
                "avatar": userinfo[3    ]
            },
            "publisher": row[7],
        })

    for row in users:
        response["data"]["users"].append({
            "userID": row[0],
            "username": row[1],
            "displayName": row[2],
            "avatar": row[3],
            "verified": row[4],
            "posts": [] #<--- how do i append somethign here
        })

    for row in posts:

        cursor.execute("SELECT * FROM users WHERE userID = %s", (row[9],))
        userinfo = cursor.fetchone()

        response["data"]["posts"].append({
            "postID": row[0],
            "isNew": row[1],
            "title": row[2],
            "date": row[3],
            "summary": row[4],
            "text": row[5],
            "image": row[6],
            "isFeatured": row[7],
            "type": row[8],
            #"author": row[9],
            "authorID": row[9],
            "author": {
                "userID": userinfo[0],
                "username": userinfo[1],
                "displayName": userinfo[2],
                "verified": userinfo[4],
                "avatar": userinfo[3]
            },
            "justShowOff": row[10],
            })
    return """jsonify(response)"""
