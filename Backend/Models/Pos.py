from mongoengine import Document, StringField, IntField, ListField, DateTimeField

class Pos(Document):
    review = StringField(required=True)

    meta = {
        'collection': 'positive_reviews',
        'db_alias': 'default',
    }