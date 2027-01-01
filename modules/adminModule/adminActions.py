# yea...
from flask import Flask, request, jsonify, make_response
import mysql.connector
import config
import json

def retrieveEverything(code, amalgumOfNewestVer, id):
    cnx = mysql.connector.connect(user=config.USERNAME, password=config.PASSWORD, host=config.DBHOST, database=config.DATABASE)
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
        cursor.execute("SELECT * FROM versionregister WHERE amalgumHash = %s", (amalgumOfNewestVer,))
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

            cursor.execute("SELECT * FROM amber_users")
            users = cursor.fetchall()

            cursor.execute("SELECT * FROM amber_posts")
            posts = cursor.fetchall()

            cursor.execute("SELECT * FROM amber_apps")
            apps = cursor.fetchall()

            cursor.execute("SELECT * FROM versionregister")
            versions = cursor.fetchall()

            response = {
                "code": "",
                "data": {
                    "posts": [],
                    "users": [],
                    "apps": [],
                    "versions": [],
                    "currentSession": {
                        "instantiator": code,
                        "uid": id
                    }
                },
                "success": True,
                "message": ""
            }

            for app in apps:
                cursor.execute("SELECT * FROM amber_users WHERE userID = %s", (app[6],))
                userinfo = cursor.fetchone()

                response["data"]["apps"].append({
                    "appID": app[0],
                    "name": app[1],
                    "description": app[2],
                    "date": app[3],
                    "itmlLink": app[4],
                    "icon": app[5],
                    "authorID": app[6],
                    "category": {
                        "categoryID": app[9],
                        "categoryName": app[10]
                    },
                    "author": {
                        "userID": userinfo[0],
                        "username": userinfo[1],
                        "displayName": userinfo[2],
                        "verified": userinfo[4],
                        "avatar": userinfo[3]
                    },
                    "compInfo": {
                        "isMobile": app[11],
                        "isApp": app[12],
                        "minimumOS": app[13]
                    },
                    "versionInfo": {
                        "version": app[8],
                        "whatsNew": app[14]
                    },
                    "publisher": app[7],
                })

            for user in users:
                response["data"]["users"].append({
                    "userID": user[0],
                    "username": user[1],
                    "displayName": user[2],
                    "avatar": user[3],
                    "verified": user[4],
                    "posts": []
                })

            for version in versions:
                response["data"]["versions"].append({
                    "versionID": version[0],
                    "clientType": version[1],
                    "version": version[2],
                    "amalgumHash": version[3],
                    "updateAvailable": version[4],
                    "killStatus": version[5],
                    "message": version[6],
                    "title": version[7]
                })

            for post in posts:
                cursor.execute("SELECT * FROM amber_users WHERE userID = %s", (post[9],))
                userinfo = cursor.fetchone()

                response["data"]["posts"].append({
                    "postID": post[0],
                    "isNew": post[1],
                    "title": post[2],
                    "date": post[3],
                    "summary": post[4],
                    "text": post[5],
                    "image": post[6],
                    "isFeatured": post[7],
                    "type": post[8],
                    "authorID": post[9],
                    "author": {
                        "userID": userinfo[0],
                        "username": userinfo[1],
                        "displayName": userinfo[2],
                        "verified": userinfo[4],
                        "avatar": userinfo[3]
                    },
                    "category": {
                        "categoryID": post[11],
                        "categoryName": post[12]
                    },
                    "justShowOff": post[10],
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