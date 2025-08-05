#!/usr/bin/env python3

from flask import Flask, render_template, request, url_for, redirect
from models.order_model import db, Order

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///orders.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/<table_number>")
def main_menu(table_number):
    return render_template('main_menu.html', table_number=table_number)

@app.route("/kitchen/")
def kitchen():
    orders = Order.query.all()
    ''' it turns out none of this was needed: the template expects an Order[]
    # this replaces the pattern of "orders = []; for order in orders: 
    to_json = lambda order: {"customer_name":order.customer_name,"order_items":order.order_items,"table_number":order.table_number}
    order_jsons = [to_json(order) for order in orders]
    app.logger.info(order_jsons)
    return render_template('kitchen.html', orders=order_jsons)
    '''
    return render_template('kitchen.html', orders=orders)

@app.route("/delete/<order_number>")
def delete(order_number):
    # delete order number
    order = Order.query.get(order_number)
    if not order:
        app.logger.error('Something\'s gone horribly wrong: we clicked to delete a nonexistent order')
    else:
        try:
            db.session.delete(order)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            app.logger.error(f'Something\'s gone horribly wrong: {e}')

    return redirect(url_for('kitchen'))

@app.route("/order/<table_number>", methods=["POST"])
def order(table_number):
    customer_name = request.form.get('customer_name')
    # order_summary = request.form.getlist('order_summary')
    order_summary = request.form.get('order_summary')
    the_dict = {
        'customer_name' : customer_name,
        'order_summary' : order_summary,
    }

    try:
        the_order = Order(customer_name, order_summary.replace('\r\n', '\n').strip(), table_number)
        db.session.add(the_order)
        db.session.commit()
        # app.logger.info('saved order!')
    except Exception as e:
        db.session.rollback()
        app.logger.error(e)
    
    return render_template('order_summary.html', the_dict=the_dict, table_number=table_number)

if __name__ == '__main__':
    app.run(debug=True)
