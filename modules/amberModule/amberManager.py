from flask import Flask, request, jsonify, make_response
import mysql.connector
import config
import json

def XMLAmberRetrieval(version, clientType, extension1, extension2, extension3): #1, AMALGUM, #2, UID, #3, ver
# http://api.bag-xml.com:5000/amber/object?a=XMLDEBUG&b=8NRXjMr6JOnrAkYbpiD0iAGU&c=1.1debug&client=2
    apptype_guide = {
    "2": "MobileMali",
    }
    appName = apptype_guide.get(clientType, "Generic")
    cnx = mysql.connector.connect(user=config.USERNAME, password=config.PASSWORD,host=config.DBHOST,database=config.DATABASE)
    cursor = cnx.cursor(buffered=True)

    print(f"[Amber API Manager] {appName}, on version {version} requested an API update.")

    #implement uid check.

    #Populate the API

    cursor.execute("SELECT * FROM amber_users")
    users = cursor.fetchall()
    cursor.execute("SELECT * FROM amber_posts")
    posts = cursor.fetchall()
    cursor.execute("SELECT * FROM amber_apps")
    apps = cursor.fetchall()

    response = {
        "code": "",
        "data": {
            "posts": [],
            "users": [],
            "apps": [],
            "currentSession": {
                "instantiator": "is_row[1]",
                "uid": "is_row[0]"
            }
        },
        "success": True,
        "message": ""
    }


    for row in apps:

        cursor.execute("SELECT * FROM amber_users WHERE userID = %s", (row[6],))
        userinfo = cursor.fetchone()

        response["data"]["apps"].append({
            "appID": row[0],
            "name": row[1],
            "description": row[2],
            "date": row[3],
            "itmlLink": row[4],
            "icon": row[5],
            "authorID": row[6],
            "category": {
                "categoryID": row[9],
                "categoryName": row[10]
            },
            "author": {
                "userID": userinfo[0],
                "username": userinfo[1],
                "displayName": userinfo[2],
                "verified": userinfo[4],
                "avatar": userinfo[3]
            },
            "compInfo": {
                "isMobile": row[11],
                "isApp": row[12],
                "minimumOS": row[13],

            },
            "versionInfo": {
                "version": row[8],
                "whatsNew": row[14]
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
            "posts": [] #<--- how do i append somethign here.(UPDATE 2026/26/12 not necessary anymore idk i solved this somehow)
        })

    for row in posts:

        cursor.execute("SELECT * FROM amber_users WHERE userID = %s", (row[9],))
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
            "category": {
                "categoryID": row[11],
                "categoryName": row[12]
            },
            "justShowOff": row[10],
            })

    return jsonify(response)




    # continue
    response = {
            "update": 1,
            "kill": 1,
            "outdateHead": "Invalid Version",
            "text": "The version you're using does not exist."
        }
    return jsonify(response)