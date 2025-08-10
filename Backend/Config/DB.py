from mongoengine import connect

def connect_db():
    connect(host='mongodb://localhost:27017/', db='MovieReviews', alias='default')

    print("Connected to MongoDB database 'MovieReviews' on localhost:27017🫡")