from flask import Flask, request, jsonify, make_response
import mysql.connector
import config
import json


def UDHandleCheck(version, clientType, extension1, extension2, extension3):

    apptype_guide = {
    "1": "Discord Classic",
    "2": "MobileMali",
    "3": "ChatGPT for Legacy iOS",
    "4": "SpaceHey",
    "5": "Spotify"
    }
    appName = apptype_guide.get(clientType, "Generic")

    print(f"[Update Manager] {appName} update check requested for client of type {clientType}, with version {version}.")

    # discord is the next due implementation!



    
    # also this is just mobilemali, discord classic needs urgent implementation too.
    # type 2 is finished, uid verification will be added later
    if(clientType == "2"):
        print(f"[Update Manager] Processing Update Query type of 2. Amalgum Hash present is {extension1} (version {version})")
        print(f"[Update Manager] [User Manager] Unique ID of requesting client is: {extension2}")
        # Database access initiation 
        integType = int(clientType)
        cnx = mysql.connector.connect(user=config.USERNAME, password=config.PASSWORD,host=config.DBHOST,database=config.DATABASE)
        # in our database, we have a version dictionary. Each version has an unique entry, along with which client, one can MANAGE that REMOTELY, thats SO COOOLLLLLLL. We can kill and sign any ver we want!!!!!!!!!!!!!!!!!!
        cursor = cnx.cursor(buffered=True)
        cursor.execute("SELECT * FROM versionregister WHERE version = %s AND clientType = %s", (version, integType))
        row = cursor.fetchone()
        # 0 versionid, 1clienttype, 2ver, 3amal, udh, 5ks, 6msg 7 title
        print(f"[Database Manager] Initiated connection with database, {len(row)} amount of entries have been selected.") #this dorsnt make sense cuz of fetchone but idc ill lrsrbve it in"2
        if row is None:
            print(f"[Update Manager] Invalid version or amalgum hash, the provided set does not exist and may have been tampered with.")
            response = {
                "code": "",
                "data": {
                    "title": "Invalid Version",
                    "message": "The version you're using does not exist.",
                    "update": 1,
                    "kill": 1
                },
                "success": False,
                "error": "The version you're using does not exist."
            }   
            return jsonify(response)
        elif row:
            print(f"[Update Manager] Returning response, version {row[2]} with verID {row[0]} has an update status of {row[4]} and a kill status of {row[5]}.")
            success = True
            if not row[4]:
                success = False

            response = {
                "code": row[1],
                "data": {
                    "title": row[7],
                    "message": row[6],
                    "update": row[4],
                    "kill": row[5]
                },
                "success": success,
                "error": row[6]
            }
            return jsonify(response)
            
        elif(clientType == "2" and "3"):
            return None