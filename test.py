import mysql.connector
import config

print("Test Start")
try:
    print("Connecting...")
    # Manually type your host IP here instead of config.DBHOST to test
    cnx = mysql.connector.connect(user=config.USERNAME, password=config.PASSWORD, host=config.DBHOST)
    print("Connected!")
    cnx.close()
except Exception as e:
    print(f"Caught Error: {e}")