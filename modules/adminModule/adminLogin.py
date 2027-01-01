#yea...
def authenticate(id, secret):

    print(f"[Admin] Initiating authentication of ::WRENCH. user.")
    cnx = mysql.connector.connect(user=config.USERNAME, password=config.PASSWORD,host=config.DBHOST,database=config.DATABASE)
    cursor = cnx.cursor(buffered=True)

    cursor.execute("SELECT * FROM admin_table WHERE id = %s AND passwd = %s", (id, secret))
    row = cursor.fetchone()

    print(f"[Admin] Userdatabase query complete.") #this dorsnt make sense cuz of fetchone but idc ill lrsrbve it in"2
        if row is None:
            print(f"[Admin] No corresponding admin account has been found.")
            response = {
                "code": "0",
                "data": {},
                "success": False,
                "error": "Please re-check your credentials"
            }   
            return jsonify(response)
        elif row:

            print(f"[Admin] Found account. Welcome!")

            response = {
                "code": row[0],
                "data": {
                    "code": row[1],
                },
                "success": True,
                "error": ""
            }
            return jsonify(response)
            

    return None