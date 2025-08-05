from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Order(db.Model):
    __tablename__ = 'orders'
    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String, nullable=False)
    order_items = db.Column(db.String, nullable=False) # just the raw, newline-separated string
    table_number = db.Column(db.Integer, nullable=False)
    
    def __init__(self, customer_name, order_items, table_number):
        self.customer_name = customer_name
        self.order_items = order_items
        self.table_number = table_number
