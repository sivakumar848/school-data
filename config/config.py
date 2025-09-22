from pymongo import MongoClient

#uri = "mongodb+srv://sivak_db_user:Fixity9919@pymongo.1a4cgyv.mongodb.net/?retryWrites=true&w=majority&appName=pymongo"
uri = "mongodb://localhost:27017"

# Create a new client and connect to the server
client = MongoClient(uri)

db=client.mySchool
students=db['students']
exams=db['exams']
ranks=db['ranks']

