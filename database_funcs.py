
import hashlib
#------------------------
from oop import *
from database import database_connection

def create_user(user_type):
    if user_type == 'customer':
        user = Customer()
    elif user_type == 'seller':
        user = Seller()
    elif user_type == 'admin':
        user = Admin()

    return user    

def sign_up(user_type): 
    user = create_user(user_type)

    connection , cur = database_connection()
    get_valid_input(user, 'name', 'Please enter your name: ')
    get_valid_input(user, 'family', 'Please enter your family: ')
    get_valid_input(user, 'ID', 'Please choose a unique ID: ')

    cur.execute( "SELECT user_id FROM users WHERE login_id = %s", (user.ID,) ) 
    if cur.fetchone() is not None:
        print('This ID already exists!') 
        cur.close() 
        connection.close() 
        return

    get_valid_input(user, 'number', 'Please enter your number: ')
    get_valid_input(user, 'password', 'Enter a safe password: ')
    user.pass_hash = hashlib.sha3_384(user.password.encode()).hexdigest()
    get_valid_input(user, 'address', 'Please write down your address: ')
    get_valid_input(user, 'gmail', 'Please enter your Gmail: ')
    role = user_type.upper()

    cur.execute("SELECT MAX(user_id) FROM users")
    last_id = cur.fetchone()[0]
    if last_id is None:
        user_id = 1
    else:
        user_id = last_id + 1

    user.user_id = user_id    

    query = """
        INSERT INTO users
        (user_id, login_id, name, family, number, password, address, gmail, role)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
    values = (user.user_id, user.ID, user.name, user.family, user.number,
                user.pass_hash, user.address, user.gmail, role)
    cur.execute(query, values)

    if user_type == 'customer':
        get_valid_input(user, 'postal_code', 'Please enter your postal code: ')
        query = """INSERT INTO customers
            (user_id, postal_code)
            VALUES (%s, %s)"""
        values = (user.user_id,
            user.postal_code)
        cur.execute(query, values)
    elif user_type =='seller':
        get_valid_input(user, 'store_name', 'Please enter your store_name: ')
        query = """INSERT INTO sellers 
            (user_id, store_name) 
            VALUES (%s, %s)"""
        values = (user.user_id, user.store_name)
        cur.execute(query, values)
    elif user_type =='admin':
        print('Your request as an admin has been submited. We will inform you if you get aproved!')
        query = """INSERT INTO ADMINS 
            (user_id, status_admin) 
            VALUES (%s, %s)"""
        values = (user.user_id, user.status)
        cur.execute(query, values)

    connection.commit()
    cur.close()
    connection.close()

def log_in(user_type):
    connection , cur = database_connection()

    ID = input('What is your ID?: ')
    password2 = input('Enter your password: ')    

    query = """
    SELECT user_id, password
    FROM users
    WHERE login_id = %s AND role = %s
    """
    values = (ID, user_type.upper())

    cur.execute(query, values)
    user = cur.fetchone()
    if user is None: 
        print(Fore.RED + 'There is no account like this!' + Fore.RESET) 
        cur.close() 
        connection.close() 
        return
    
    user_id = user[0] 
    stored_password = user[1]

    if user_type == 'admin': 
        query = """ SELECT status_admin FROM admins WHERE user_id = %s """ 
        cur.execute(query, (user_id,)) 
        admin = cur.fetchone() 
        if admin is None or admin[0] not in ['MAIN', 'APPROVED']: 
            print( Fore.RED + 'Your account has not been approved yet!' + Fore.RESET ) 
            cur.close() 
            connection.close() 
            return
        
    pass_hash2 = hashlib.sha3_384( password2.encode() ).hexdigest()

    if stored_password == pass_hash2: 
        print(Fore.GREEN + 'You have logged in!' + Fore.RESET) 
        cur.close() 
        connection.close() 
        return user_id
    else: print(Fore.RED + 'Your password is not correct!' + Fore.RESET) 
    cur.close() 
    connection.close() 
    return

def get_seller_store(code):
    connection , cur = database_connection()
    query = """ SELECT seller_id FROM products WHERE code = %s"""
    cur.execute(query, (code,))
    result = cur.fetchone()

    if not result:
        print(Fore.RED,'There is something wrong with this product. Our colleagues will look for that.',Fore.RESET)
        cur.close() 
        connection.close() 
        return
    
    seller_id = result[0]
    #print(result)
    query = """SELECT store_name FROM sellers WHERE user_id = %s"""
    cur.execute(query, (seller_id,))
    store_name = cur.fetchone()

    if not store_name:
        print(Fore.RED,'There is something wrong with this product. Our colleagues will look for that.',Fore.RESET)
        cur.close() 
        connection.close() 
        return

    cur.close() 
    connection.close() 
    return store_name[0]

def product_kinds():
    ch = input(Fore.MAGENTA + '    Dear user please chose your kind of product:\n'
                    '      1.Laptop\n'
                    '      2.Mobile\n'
                    '      3.Camera\n'
                    '      4.Back to the main menue' + Fore.RESET)
    if ch == '1':
        product_type = 'laptop'            
    elif ch == '2':
        product_type = 'mobile'
    elif ch == '3':                 
        product_type = 'camera'
    elif ch == '4':
        return 
    else:
        print(Fore.RED + 'Invalid choice!' + Fore.RESET)
        return  
    return product_type
    
def show_products(user_ID):
    product_type = product_kinds()
    connection , cur = database_connection()
    if product_type == 'laptop':
        query = """SELECT brand , model , price , code FROM products WHERE code LIKE 'L%' AND status = %s """
    elif product_type == 'mobile':
        query = """SELECT brand , model , price , code FROM products WHERE code LIKE 'M%' AND status = %s """
    elif product_type == 'camera':
        query = """SELECT brand , model , price , code FROM products WHERE code LIKE 'C%' AND status = %s """
    else:
        print('Invalid product type.')
        cur.close()
        connection.close()
        return
    
    cur.execute(query, ('APPROVED',))
    result = cur.fetchall()
    if not result:
        print(f'We do not have any {product_type} here')
        cur.close()
        connection.close()
        return    
    n = 1
    for i in result:
        print(f'{n}. brand: {i[0]} model: {i[1]} price: {i[2]} code: {i[3]}')
        n+=1

    pick_products(user_ID, product_type)

    cur.close()
    connection.close()
    return    

def search_product():
    product_type = product_kinds()
    if product_type == 'laptop':
        code = 'L'
    elif product_type == 'mobile':
        code = 'M'
    elif product_type == 'camera':
        code = 'C'
    connection , cur = database_connection()
    ch = input('    What do want to search for?\n'
               '    1.brand\n'
               '    2.model\n'
               '    3.code\n'
               '    4.back to the product menu')    
    if ch == '1':
        search_brand = input('Enter the brand you are looking for:')
        query = """SELECT brand , model , price FROM products WHERE brand LIKE %s AND code LIKE %s AND status = %s """
        cur.execute(query, (f'%{search_brand}%', f'{code}%', 'APPROVED'))
    elif ch == '2':
        search_model = input('Enter the model you are looking for:')
        query = """SELECT brand , model , price FROM products WHERE model LIKE %s AND code LIKE %s AND status = %s """
        cur.execute(query, (f'%{search_model}%', f'{code}%', 'APPROVED'))
    elif ch == '3':
        search_code = input('Enter the code you are looking for:')
        if not search_code.startswith(code):
            print(f'Please enter a valid code for {product_type}.')
            cur.close()
            connection.close()
            return
        query = """SELECT brand , model , price FROM products WHERE code = %s AND status = %s """
        cur.execute(query, (f'%{search_code}%', 'APPROVED'))
    elif ch == '4':
        cur.close()
        connection.close()
        return
    else:
        print('Invalid choice!')
        cur.close()
        connection.close()
        return
    res = cur.fetchall()
    if not res:
        print(f'We do not have any {product_type} here')
    n = 1
    for i in res:
        print(f'{n}. brand: {i[0]} model: {i[1]} price: {i[2]}')
        n+=1

    cur.close()
    connection.close()
    return    

def pick_products(user_ID, product_type):
    connection , cur = database_connection()
    cart = Shopping_cart(user_ID)
    
    if product_type == 'laptop':
        code = 'L'
    elif product_type == 'mobile':
        code = 'M'
    elif product_type == 'camera':
        code = 'C'
    else:
        cur.close()
        connection.close()
        return 'invalid enterance'

    ch = input('Enter the code you want to pick:').strip()  
    query = """SELECT brand , model , price FROM products WHERE code = %s AND status = %s """
    if not ch.startswith(code):
        print(f'Please enter a valid code for {product_type}.')
        cur.close()
        connection.close()
        return
    
    cur.execute(query, (ch, 'APPROVED'))  
    res = cur.fetchone()

    '''print('Product type:', product_type)
    print('Entered code:', repr(ch))

    cur.execute(query, (ch, 'APPROVED'))
    res = cur.fetchone()

    print('Query result:', res)

    print('Query result:', res)'''
    if not res:
        print('Product not found or not available.')
        cur.close()
        connection.close()
        return

    asurance = input(f'{res}\n'
                'is this the product you want?(y/n)') 
    if asurance.lower() == 'y':
        cart.add_item(ch, user_ID)
        cur.close()
        connection.close()
        print('The product has been added to your shopping cart!')
    else:
        cur.close()
        connection.close()
        return

def delete_product(seller_id):
    connection, cur = database_connection()
    
    try:
        query = """
            SELECT product_id, code, brand, model, status
            FROM products
            WHERE seller_id = %s
        """
        cur.execute(query, (seller_id,))
        products = cur.fetchall()

        if not products:
            print('You have no products to delete!')
            return

        print('\nYour products:')

        for product in products:
            product_id, code, brand, model, status = product
            print(
                f'ID: {product_id} | Code: {code} | '
                f'Brand: {brand} | Model: {model} | Status: {status}'
            )

        code = input('\nEnter the code of the product to delete: ').strip()

        query = """
            SELECT product_id
            FROM products
            WHERE code = %s AND seller_id = %s
        """
        cur.execute(query, (code, seller_id))
        result = cur.fetchone()

        if result is None:
            print('Product not found or it does not belong to you!')
            return

        product_id = result[0]

        confirm = input(
            f'Are you sure you want to delete product {code}? (y/n): '
        ).strip().lower()

        if confirm != 'y':
            print('Product deletion cancelled.')
            return

        cur.execute(
            "DELETE FROM cart_items WHERE product_id = %s",
            (product_id,)
        )

        cur.execute(
            "DELETE FROM inventory WHERE product_id = %s",
            (product_id,)
        )

        cur.execute(
            "DELETE FROM laptops WHERE product_id = %s",
            (product_id,)
        )

        cur.execute(
            "DELETE FROM mobiles WHERE product_id = %s",
            (product_id,)
        )

        cur.execute(
            "DELETE FROM cameras WHERE product_id = %s",
            (product_id,)
        )

        cur.execute(
            "DELETE FROM products WHERE product_id = %s AND seller_id = %s",
            (product_id, seller_id)
        )

        connection.commit()
        print(f'Product {code} was deleted successfully!')

    except Exception as e:
        connection.rollback()
        print(f'Error deleting product: {e}')

    finally:
        cur.close()
        connection.close()

def add_product(seller_id, product_type):
    connection, cur = database_connection()

    try:
        
        if product_type not in ('laptop', 'mobile', 'camera'):
            print('Invalid product type!')
            return

        if product_type == 'laptop':
            product = Laptop()
        elif product_type == 'mobile':
            product = Mobile()
        else:
            product = Camera()

        get_valid_input(product, 'code', 'Enter the code: ')
        code = product.code

        cur.execute(
            "SELECT product_id FROM products WHERE code = %s",
            (code,)
        )

        if cur.fetchone():
            print('This product code already exists!')
            return
        
        get_valid_input(product, 'code', 'Enter the code: ')
        code = product.code
        get_valid_input(product, 'brand', 'Enter the brand name: ')
        brand = product.brand
        get_valid_input(product, 'model', 'Enter the product model: ')
        model = product.model
        get_valid_input(product, 'price', 'Enter the price: ')
        price = product.price
        get_valid_input(product, 'color', 'Enter the color: ')
        color = product.color
        get_valid_input(product, 'warranty', 'Enter the warranty: ')
        warranty = product.warranty

        while True:
            try:
                quantity = int(input('Enter the available quantity: '))

                if quantity > 0:
                    break

                print('Quantity must be greater than zero!')

            except ValueError:
                print('Please enter a valid integer!')

        cur.execute("SELECT MAX(product_id) FROM products")
        result = cur.fetchone()

        if result[0] is None:
            product_id = 1
        else:
            product_id = result[0] + 1

        query = """
            INSERT INTO products
            (product_id, code, brand, model, price, color,
            warranty, status, seller_id, product_type)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        cur.execute(query, (
            product_id,
            code,
            brand,
            model,
            price,
            color,
            warranty,
            'PENDING',
            seller_id,
            product_type
        ))

        if product_type == 'laptop':
            get_valid_input(product, 'SD_card', 'Enter the type of SD card: ')
            SD_card = product.SD_card
            
            laptop = Laptop()
            laptop.code = code
            laptop.brand = brand
            laptop.model = model
            laptop.price = price
            laptop.color = color
            laptop.warranty = warranty
            laptop.SD_card = SD_card

            query = """
                INSERT INTO laptops (product_id, sd_card)
                VALUES (%s, %s)
            """

            cur.execute(query, (product_id, laptop.SD_card))

        elif product_type == 'mobile':
            get_valid_input(product, 'ram', 'Enter the type of RAM: ')
            ram = product.ram
            get_valid_input(product, 'storage', 'Enter the storage: ')
            storage = product.storage
            get_valid_input(product, 'record_quality', 'Enter the record quality: ')
            record_quality = record_quality
            get_valid_input(product, 'battery', 'Enter the battery: ')
            battery = product.battery
            get_valid_input(product, 'OS', 'Enter the OS: ')
            OS = product.OS
            get_valid_input(product, 'sim_card', 'Enter the SIM card type: ')
            sim_card = product.sim_card

            mobile = Mobile()
            mobile.code = code
            mobile.brand = brand
            mobile.model = model
            mobile.price = price
            mobile.color = color
            mobile.warranty = warranty
            mobile.ram = ram
            mobile.storage = storage
            mobile.record_quality = record_quality
            mobile.battery = battery
            mobile.OS = OS
            mobile.sim_card = sim_card

            query = """
                INSERT INTO mobiles
                (product_id, ram, storage, record_quality,
                battery, os, sim_card)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """

            cur.execute(query, (
                product_id,
                mobile.ram,
                mobile.storage,
                mobile.record_quality,
                mobile.battery,
                mobile.OS,
                mobile.sim_card
            ))

        elif product_type == 'camera':
            get_valid_input(product, 'record_quality', 'Enter the record quality: ')
            record_quality = product.record_quality
            get_valid_input(product, 'SD_card', 'Enter the SD card type: ')
            SD_card = product.SD_card
            get_valid_input(product, 'sensor', 'Enter the sensor: ')
            sensor = product.sensor
            get_valid_input(product, 'resolution', 'Enter the resolution: ')
            resolution = product.resolution
            get_valid_input(product, 'lenz', 'Enter the lens: ')
            lenz = product.lenz
            get_valid_input(product, 'optical_zoom', 'Enter the optical zoom: ')
            optical_zoom = product.optical_zoom

            camera = Camera()
            camera.code = code
            camera.brand = brand
            camera.model = model
            camera.price = price
            camera.color = color
            camera.warranty = warranty
            camera.record_quality = record_quality
            camera.SD_card = SD_card
            camera.sensor = sensor
            camera.resolution = resolution
            camera.lenz = lenz
            camera.optical_zoom = optical_zoom

            query = """
                INSERT INTO cameras
                (product_id, record_quality, sd_card, sensor,
                resolution, lenz, optical_zoom)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """

            cur.execute(query, (
                product_id,
                camera.record_quality,
                camera.SD_card,
                camera.sensor,
                camera.resolution,
                camera.lenz,
                camera.optical_zoom
            ))

        query = """
            INSERT INTO inventory (product_id, quantity)
            VALUES (%s, %s)
        """

        cur.execute(query, (product_id, quantity))

        connection.commit()

        print(f'Product {code} added successfully!')
        print(f'Product ID: {product_id}')
        print(f'Initial quantity: {quantity}')
        print('The product is waiting for admin approval.')

    except Exception as e:
        connection.rollback()
        print(f'Error adding product: {e}')

    finally:
        cur.close()
        connection.close()

def edit_product(seller_id):
    connection, cur = database_connection()

    try:
        query = """
            SELECT product_id, code, brand, model, price, status, product_type
            FROM products
            WHERE seller_id = %s
        """
        cur.execute(query, (seller_id,))
        products = cur.fetchall()

        if not products:
            print('You have no products to edit!')
            return

        print('\nYour products:')

        for product in products:
            product_id, code, brand, model, price, status, product_type = product

            print(
                f'Code: {code} | Brand: {brand} | '
                f'Model: {model} | Price: {price} | '
                f'Type: {product_type} | Status: {status}'
            )
            
        code = input('\nEnter the code of the product to edit: ').strip()

        query = """
            SELECT product_id, product_type, status
            FROM products
            WHERE code = %s AND seller_id = %s
        """
        cur.execute(query, (code, seller_id))
        product = cur.fetchone()

        if product is None:
            print('Product not found or it does not belong to you!')
            return

        product_id, product_type, status = product

        print(f'\nSelected product: {code}')
        print(f'Current status: {status}')

        while True:
            print('\nWhat do you want to edit?')
            print('1. Brand')
            print('2. Model')
            print('3. Price')
            print('4. Color')
            print('5. Warranty')
            print('6. Quantity')
            print('7. Specific specifications')
            print('8. Cancel')

            choice = input('Choose an option: ').strip()

            if choice == '8':
                print('Editing cancelled.')
                break

            elif choice in ('1', '2', '3', '4', '5'):

                columns = {
                    '1': 'brand',
                    '2': 'model',
                    '3': 'price',
                    '4': 'color',
                    '5': 'warranty'
                }

                column = columns[choice]

                new_value = input(
                    f'Enter the new {column}: '
                ).strip()

                if not new_value:
                    print('Value cannot be empty!')
                    continue

                if column == 'price':
                    try:
                        new_value = float(new_value)

                        if new_value <= 0:
                            print('Price must be greater than zero!')
                            continue

                    except ValueError:
                        print('Please enter a valid price!')
                        continue

                query = f"""
                    UPDATE products
                    SET {column} = %s, status = %s
                    WHERE product_id = %s AND seller_id = %s
                """

                cur.execute(
                    query,
                    (new_value, 'PENDING', product_id, seller_id)
                )

                connection.commit()

                print('Product updated successfully!')
                print('The product is now waiting for admin approval.')
                break

            elif choice == '6':

                while True:
                    try:
                        quantity = int(
                            input('Enter the new quantity: ')
                        )

                        if quantity < 0:
                            print('Quantity cannot be negative!')
                            continue

                        break

                    except ValueError:
                        print('Please enter a valid integer!')

                query = """
                    UPDATE inventory
                    SET quantity = %s
                    WHERE product_id = %s
                """

                cur.execute(query, (quantity, product_id))

                if cur.rowcount == 0:
                    print('Inventory record not found!')
                    connection.rollback()
                    continue

                query = """
                    UPDATE products
                    SET status = %s
                    WHERE product_id = %s AND seller_id = %s
                """

                cur.execute(
                    query,
                    ('PENDING', product_id, seller_id)
                )

                connection.commit()

                print('Quantity updated successfully!')
                print('The product is now waiting for admin approval.')
                break

            elif choice == '7':

                if product_type == 'laptop':
                    table = 'laptops'
                    fields = {
                        '1': ('sd_card', 'SD card type')
                    }

                elif product_type == 'mobile':
                    table = 'mobiles'
                    fields = {
                        '1': ('ram', 'RAM'),
                        '2': ('storage', 'Storage'),
                        '3': ('record_quality', 'Record quality'),
                        '4': ('battery', 'Battery'),
                        '5': ('os', 'Operating system'),
                        '6': ('sim_card', 'SIM card type')
                    }

                elif product_type == 'camera':
                    table = 'cameras'
                    fields = {
                        '1': ('record_quality', 'Record quality'),
                        '2': ('sd_card', 'SD card type'),
                        '3': ('sensor', 'Sensor'),
                        '4': ('resolution', 'Resolution'),
                        '5': ('lenz', 'Lens'),
                        '6': ('optical_zoom', 'Optical zoom')
                    }

                else:
                    print('Unknown product type!')
                    continue

                print('\nChoose a specification to edit:')

                for key, value in fields.items():
                    print(f'{key}. {value[1]}')

                print('0. Cancel')

                spec_choice = input('Your choice: ').strip()

                if spec_choice == '0':
                    continue

                if spec_choice not in fields:
                    print('Invalid choice!')
                    continue

                column, label = fields[spec_choice]

                new_value = input(
                    f'Enter the new {label}: '
                ).strip()

                if not new_value:
                    print('Value cannot be empty!')
                    continue

                query = f"""
                    UPDATE {table}
                    SET {column} = %s
                    WHERE product_id = %s
                """

                cur.execute(query, (new_value, product_id))

                if cur.rowcount == 0:
                    print('Specification record not found!')
                    connection.rollback()
                    continue

                query = """
                    UPDATE products
                    SET status = %s
                    WHERE product_id = %s AND seller_id = %s
                """

                cur.execute(
                    query,
                    ('PENDING', product_id, seller_id)
                )

                connection.commit()

                print('Product specifications updated successfully!')
                print('The product is now waiting for admin approval.')
                break

            else:
                print('Invalid choice! Please try again.')

    except Exception as e:
        connection.rollback()
        print(f'Error editing product: {e}')

    finally:
        cur.close()
        connection.close()

def get_valid_input(user, attribute, prompt):
    while True:
        try:
            value = input(prompt)
            setattr(user, attribute, value)
            print(f'{attribute} accepted!')
            return
        except ValueError as e:
            print(Fore.RED + str(e) + Fore.RESET)