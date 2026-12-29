
from functions import *
from database_funcs import *

while True:
        chose = main_list()

        if chose == '4':
                print('Goodbye!')
                break

        elif chose == '1':
                user_type = 'customer'
                print('******************')
                enter = entrance()

                if enter == '1':
                        sign_up(user_type)

                elif enter == '2':
                        user_ID = log_in(user_type)
                        if user_ID is not None:
                                customer_menu(user_ID)

                elif enter == '3':
                        result = pick_products(user_ID) 
                        if result: 
                                print(result)

        elif chose == '2':
                user_type = 'seller'
                print('******************')
                enter = entrance()

                if enter == '1':
                        sign_up(user_type)

                elif enter == '2':
                        user_ID = log_in(user_type)
                        if user_ID is not None:
                                seller_menu(user_ID, user_type)

                elif enter == '3':
                        continue

        elif chose == '3':
                user_type = 'admin'
                print('******************')
                enter = entrance()

                if enter == '1':
                        sign_up(user_type)

                elif enter == '2':
                        user_ID = log_in(user_type)
                        if user_ID is not None:
                                admin_menue(user_ID)

                elif enter == '3':
                        ConnectionRefusedError