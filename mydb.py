import mysql.connector

dataBase = mysql.connector.connect(
	host = 'localhost',
	user = 'root',
	passwd = 'password2300'

	)

cursorObject = dataBase.cursor()

cursorObject.execute("CREATE DATABASE KSigData")

print("All Done!")