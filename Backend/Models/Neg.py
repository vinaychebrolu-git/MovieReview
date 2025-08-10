from mongoengine import Document, StringField, IntField, ListField, DateTimeField

class Neg(Document):
    review = StringField(required=True)

    meta = {
        'collection': 'negative_reviews',
        'db_alias': 'default',
    }