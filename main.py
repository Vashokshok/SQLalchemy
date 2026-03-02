from models import metadata
from database import engine
from crud import add_products, get_products, see_products, update_products, delete_ptoduct

# metadata.create_all(engine)

# add_products('Ломтишка', 20, 50)
# add_products('Рулик', 25, 40)
# add_products('Джумка', 30, 30)

# list_more = get_products()
# for prod in list_more:
#     print(prod)


# print(see_products('Ломтишка'))


# update_products(3, 45, 60)

delete_ptoduct('Джумка')