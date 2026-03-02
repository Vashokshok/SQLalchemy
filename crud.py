from sqlalchemy import insert, select, update, delete
from database import engine
from models import products


def add_products(name, price, quantity):
    try:
        stmt = insert(products).values(name=name, price=price, quantity=quantity)
        with engine.connect() as conn:
            conn.execute(stmt)
            conn.commit()
    except TypeError as e:
        print(f'Ошбка:{e} не правильный ввод данных')


def get_products():
    stmt = select(products)
    with engine.connect()as conn:
        result = conn.execute(stmt)
        return result.fetchall()
    

def see_products(name):
    stmt = select(products).where(products.c.name == name)
    with engine.connect() as conn:
        result = conn.execute(stmt)
        return result.fetchone()


def update_products(products_id, price, quantity):
    stmt = update(products).where(products.c.id == products_id).values(price=price, quantity=quantity)
    with engine.connect() as conn:
        conn.execute(stmt)
        conn.commit()


def delete_ptoduct(product_name):
    stmt = delete(products).where(products.c.name == product_name)
    with engine.connect() as conn:
        result = conn.execute(stmt)
        conn.commit()
        if result.rowcount == 0:
            print(f"Товара '{product_name}' нет в базе")
        else:
            print(f"Товар '{product_name}' удален")