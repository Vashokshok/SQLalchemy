from sqlalchemy import Integer, Column, String, Table, MetaData


metadata = MetaData()

products = Table(
    'products', metadata,
    Column('id', Integer, primary_key=True),
    Column('name', String, nullable=False),
    Column('price', Integer),
    Column('quantity', Integer)

)