

from colorama import Fore

from database import database_connection

class Person:
      def __init__(self):
            self._name = ''
            self._family = ''
            self._ID = ''
            self._number = ''
            self._password = ''
            self._address = '' 
            self._gmail = ''

      def get(self, name, family, ID, number, password, address, gmail):
            self.name = name
            self.family = family
            self.ID = ID
            self.number = number
            self.password = password
            self.address = address
            self.gmail = gmail
      
      #name
      @property
      def name(self):
            return self._name

      @name.setter
      def name(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Name cannot be empty!')

            elif not value.isalpha():
                  raise ValueError('Name should only include alphabet!')

            elif len(value) < 3:
                  raise ValueError('Name should have at least 3 characters!')

            self._name = value

      #family
      @property
      def family(self):
            return self._family

      @family.setter
      def family(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Family cannot be empty!')

            elif not value.isalpha():
                  raise ValueError('Family should only include alphabet!')

            elif len(value) < 3:
                  raise ValueError('Family should have at least 3 characters!')

            self._family = value

      #ID
      @property
      def ID(self):
            return self._ID

      @ID.setter
      def ID(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('ID cannot be empty!')
            
            self._ID = value
            
      #number
      @property
      def number(self):
            return self._number

      @number.setter
      def number(self, value):
            value = str(value).strip()
            if not value.isdigit() or len(value) != 11:
                  raise ValueError('The number should contain exactly 11 digits!')
            
            self._number = value

      #password
      @property
      def password(self):
            return self._password

      @password.setter
      def password(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Password cannot be empty!')
            
            self._password = value

      #address
      @property
      def address(self):
            return self._address

      @address.setter
      def address(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Address cannot be empty!')
                  
            self._address = value

      #gmail
      @property
      def gmail(self):
            return self._gmail

      @gmail.setter
      def gmail(self, value):
            value = str(value.strip())
            if not value.endswith('@gmail.com') or len(value) <= len('@gmail.com'):
                  raise ValueError('The Gmail address should be valid!')
            
            self._gmail = value
                

class Customer(Person): 
      def __init__(self):
            super().__init__()
            self._shopping_cart = []
            self._cart_history = '' 
            self._postal_code = ''
            self._search_history = ''
            self._intrests = []
        
      def get(self, name, family, ID, number, password, address, gmail, postal_code):
            self.name = name
            self.family = family
            self.ID = ID
            self.number = number
            self.password = password
            self.address = address
            self.gmail = gmail
            self.postal_code = postal_code

      @property
      def postal_code(self):
            return self._postal_code

      @postal_code.setter
      def postal_code(self, value):
            value = str(value).strip()

            if not value.isdigit() or len(value) != 10:
                  raise ValueError('Postal code should contain exactly 10 digits!')

            self._postal_code = value
          
class Seller(Person):             
      def __init__(self):
            super().__init__()
            self._store_name = ''
            self._comments = []

      def get(self, name, family, ID, number, password, address, gmail, store_name):
            self.name = name
            self.family = family
            self.ID = ID
            self.number = number
            self.password = password
            self.address = address
            self.gmail = gmail
            self.store_name = store_name        

      @property
      def store_name(self):
            return self._store_name

      @store_name.setter
      def store_name(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Store name cannot be empty!')

            elif len(value) < 3:
                  raise ValueError('Store name should have at least 3 characters!')
            
            self._store_name = value
    
class Admin(Person):
      def __init__(self):
              super().__init__() 
              self._status = 'PENDING'

      def get(self, name, family, ID, number, password, address, gmail):
            self.name = name
            self.family = family
            self.ID = ID
            self.number = number
            self.password = password
            self.address = address
            self.gmail = gmail     

      @property
      def status(self):
            return self._status

      @status.setter
      def status(self, value):
            valid_statuses = ['PENDING', 'APPROVED', 'REJECTED', 'MAIN']
            value = str(value).strip().upper()

            if value not in valid_statuses:
                  raise ValueError('Invalid status!')

            self._status = value

      def review_products(self, product_type):
            connection, cur = database_connection()

            try:
                  query = """
                        SELECT product_id, code, brand, model, price, product_type
                        FROM products
                        WHERE status = %s AND product_type = %s
                  """
                  cur.execute(query, ('PENDING', product_type))
                  products = cur.fetchall()

                  if not products:
                        print('There are no products waiting for approval!')
                        return
                        

                  for product in products:
                        product_id, code, brand, model, price, product_type = product

                        print('\nProduct information:')
                        print(f'Code: {code}')
                        print(f'Brand: {brand}')
                        print(f'Model: {model}')
                        print(f'Price: {price}')
                        print(f'Type: {product_type}')

                        while True:
                              choice = input(
                              'Approve or reject this product? (y/n): '
                              ).strip().lower()

                              if choice == 'y':
                                    status = 'APPROVED'
                                    break

                              elif choice == 'n':
                                    status = 'REJECTED'
                                    break

                              else:
                                    print('Invalid input! Please enter y or n.')

                        query = """
                              UPDATE products
                              SET status = %s
                              WHERE product_id = %s
                        """
                        cur.execute(query, (status, product_id))

                        print(f'Product {code} has been {status.lower()}.')

                  connection.commit()
                  print('\nAll product reviews have been saved.')

            except Exception as e:
                  connection.rollback()
                  print(f'Error reviewing products: {e}')

            finally:
                  cur.close()
                  connection.close()


      def review_admins(self):
            connection, cur = database_connection()

            try:
                  query = """
                        SELECT users.user_id, users.name, users.family,
                              users.login_id, users.gmail, admins.status_admin
                        FROM users
                        JOIN admins ON users.user_id = admins.user_id
                        WHERE admins.status_admin = %s
                  """
                  cur.execute(query, ('PENDING',))
                  admins = cur.fetchall()

                  if not admins:
                        print('There are no admins waiting for approval!')
                        return

                  for admin in admins:
                        user_id, name, family, login_id, gmail, status_admin = admin

                        print('\nAdmin information:')
                        print(f'ID: {user_id}')
                        print(f'Name: {name} {family}')
                        print(f'Username: {login_id}')
                        print(f'Gmail: {gmail}')

                        while True:
                              choice = input(
                                    'Approve or reject this admin? (y/n): '
                              ).strip().lower()

                              if choice == 'y':
                                    status = 'APPROVED'
                                    break

                              elif choice == 'n':
                                    status = 'REJECTED'
                                    break

                              else:
                                    print('Invalid input! Please enter y or n.')

                        query = """
                        UPDATE admins
                        SET status_admin = %s
                        WHERE user_id = %s
                        """
                        cur.execute(query, (status, user_id))

                        print(f'Admin {login_id} has been {status.lower()}.')

                  connection.commit()
                  print('\nAll admin reviews have been saved.')

            except Exception as e:
                  connection.rollback()
                  print(f'Error reviewing admins: {e}')

            finally:
                  cur.close()
                  connection.close()


class Product:
      def __init__(self):
            self._code = ''
            self._brand = ''
            self._model = ''
            self._price = 0
            self._color = ''
            self._warranty = ''

      def get(self, code, brand, model, price, color, warranty):
            self.code = code
            self.brand = brand
            self.model = model
            self.price = price
            self.color = color
            self.warranty = warranty   

      @property
      def code(self):
            return self._code

      @code.setter
      def code(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Product code cannot be empty!')
            
            self._code = value

      @property
      def brand(self):
            return self._brand

      @brand.setter
      def brand(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Brand cannot be empty!')

            elif len(value) < 2:
                  raise ValueError('Brand should have at least 2 characters!')
                  
            self._brand = value

      @property
      def model(self):
            return self._model

      @model.setter
      def model(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Model cannot be empty!')

            elif len(value) < 2:
                  raise ValueError('Model should have at least 2 characters!')
            
            self._model = value

      @property
      def price(self):
            return self._price

      @price.setter
      def price(self, value):
            try:
                  value = float(value)
            except (TypeError, ValueError):
                  raise ValueError('Price should be a number!')

            if value <= 0:
                  raise ValueError('Price should be bigger than 0!')

            self._price = value

      @property
      def color(self):
            return self._color

      @color.setter
      def color(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Color cannot be empty!')
            elif len(value) < 3:
                  raise ValueError('Color should have at least 3 characters!')

            self._color = value

      @property
      def warranty(self):
            return self._warranty

      @warranty.setter
      def warranty(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Warranty cannot be empty!')

            self._warranty = value            

class Laptop(Product):
      def __init__(self):
            super().__init__()
            self._SD_card = '' 

      def get(self, code, brand, model, price, color, warranty, SD_card):
            self.code = code
            self.brand = brand
            self.model = model
            self.price = price
            self.color = color
            self.warranty = warranty  
            self.SD_card = SD_card 

      @property
      def SD_card(self):
            return self._SD_card

      @SD_card.setter
      def SD_card(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('SD card information cannot be empty!')

            self._SD_card = value
                       
class Mobile(Product):
      def __init__(self):
            super().__init__() 
            self._ram = ''
            self._storage = ''
            self._record_quality = ''
            self._battery = ''
            self._OS = ''
            self._sim_card = ''

      def get(self, code, brand, model, price, color, warranty, ram, storage, record_quality, battery, OS, sim_card):
            self.code = code
            self.brand = brand
            self.model = model
            self.price = price
            self.color = color
            self.ram = ram
            self.storage = storage
            self.record_quality = record_quality
            self.battery = battery
            self.OS = OS
            self.sim_card = sim_card
            self.warranty = warranty    

      @property
      def ram(self):
            return self._ram

      @ram.setter
      def ram(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('RAM cannot be empty!')

            self._ram = value

      @property
      def storage(self):
            return self._storage

      @storage.setter
      def storage(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Storage cannot be empty!')

            self._storage = value

      @property
      def record_quality(self):
            return self._record_quality

      @record_quality.setter
      def record_quality(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Recording quality cannot be empty!')

            self._record_quality = value  

      @property
      def battery(self):
            return self._battery

      @battery.setter
      def battery(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Battery information cannot be empty!')

            self._battery = value         

      @property
      def OS(self):
            return self._OS

      @OS.setter
      def OS(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Operating system cannot be empty!')

            self._OS = value

      @property
      def sim_card(self):
            return self._sim_card

      @sim_card.setter
      def sim_card(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('SIM card information cannot be empty!')

            self._sim_card = value    

class Camera(Product):
      def __init__(self):
             super().__init__() 
             self._record_quality = ''
             self._SD_card = ''
             self._sensor = ''
             self._resolution = ''
             self._lenz = ''
             self._optical_zoom = ''

      def get(self, code, brand, model, price, color, warranty, record_quality, SD_card, sensor, resolution, lenz, optical_zoom):
            self.code = code
            self.brand = brand
            self.model = model
            self.price = price
            self.color = color
            self.record_quality = record_quality
            self.SD_card = SD_card
            self.sensor = sensor
            self.resolution = resolution
            self.lenz = lenz
            self.optical_zoom = optical_zoom
            self.warranty = warranty       

      @property
      def record_quality(self):
            return self._record_quality

      @record_quality.setter
      def record_quality(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Recording quality cannot be empty!')

            self._record_quality = value

      @property
      def SD_card(self):
            return self._SD_card

      @SD_card.setter
      def SD_card(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('SD card information cannot be empty!')

            self._SD_card = value  

      @property
      def sensor(self):
            return self._sensor

      @sensor.setter
      def sensor(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Sensor information cannot be empty!')

            self._sensor = value

      @property
      def resolution(self):
            return self._resolution

      @resolution.setter
      def resolution(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Resolution cannot be empty!')

            self._resolution = value

      @property
      def lenz(self):
            return self._lenz

      @lenz.setter
      def lenz(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Lens information cannot be empty!')

            self._lenz = value

      @property
      def optical_zoom(self):
            return self._optical_zoom

      @optical_zoom.setter
      def optical_zoom(self, value):
            value = str(value).strip()

            if not value:
                  raise ValueError('Optical zoom cannot be empty!')

            self._optical_zoom = value

class Shopping_cart:
      def __init__(self, user_ID):
            self.ID = user_ID

      def get_current_cart(self, user_ID):
            connection, cur = database_connection()
            try:
                  query = """
                        SELECT cart_id
                        FROM shopping_carts
                        WHERE customer_id = %s AND status = %s
                  """
                  cur.execute(query, (user_ID, 'CURRENT'))
                  result = cur.fetchone()

                  if result:
                        return result[0]

                  query = """
                        INSERT INTO shopping_carts (customer_id, status)
                        VALUES (%s, %s)
                  """
                  cur.execute(query, (user_ID, 'CURRENT'))
                  connection.commit()

                  return cur.lastrowid

            except Exception as e:
                  connection.rollback()
                  print(f'Error getting current cart: {e}')
                  return None

            finally:
                  cur.close()
                  connection.close()
        
      
      def add_item(self, product_code, user_ID):
            connection, cur = database_connection()

            try:
                  cart_id = self.get_current_cart(user_ID)

                  if cart_id is None:
                        print('No current cart found!')
                        return

                  query = """
                        SELECT products.product_id, inventory.quantity
                        FROM products
                        JOIN inventory
                        ON products.product_id = inventory.product_id
                        WHERE products.code = %s
                        AND products.status = %s
                  """
                  cur.execute(query, (product_code, 'APPROVED'))
                  result = cur.fetchone()

                  if result is None:
                        print('Product not found or not available!')
                        return

                  product_id = result[0]
                  stock_quantity = result[1]

                  if stock_quantity <= 0:
                        print('This product is out of stock!')
                        return

                  query = """
                        SELECT quantity
                        FROM cart_items
                        WHERE cart_id = %s AND product_id = %s
                  """
                  cur.execute(query, (cart_id, product_id))
                  result = cur.fetchone()

                  if result:
                        current_quantity = result[0]

                        if current_quantity >= stock_quantity:
                              print('Not enough stock available!')
                              return

                        query = """
                              UPDATE cart_items
                              SET quantity = quantity + 1
                              WHERE cart_id = %s AND product_id = %s
                        """
                        cur.execute(query, (cart_id, product_id))

                  else:
                        query = """
                              INSERT INTO cart_items
                              (cart_id, product_id, quantity)
                              VALUES (%s, %s, %s)
                        """
                        cur.execute(query, (cart_id, product_id, 1))

                  connection.commit()
                  print('The product has been added to your shopping cart!')

            except Exception as e:
                  connection.rollback()
                  print(f'Error adding product to cart: {e}')

            finally:
                  cur.close()
                  connection.close()


      
      
      def delete_item(self, product_code, user_ID):
            connection, cur = database_connection()

            try:
                  query = """
                        SELECT cart_id
                        FROM shopping_carts
                        WHERE customer_id = %s AND status = %s
                  """
                  cur.execute(query, (user_ID, 'CURRENT'))
                  result = cur.fetchone()

                  if result is None:
                        print('Your shopping cart is empty!')
                        return

                  cart_id = result[0]

                  query = """
                        SELECT product_id
                        FROM products
                        WHERE code = %s
                  """
                  cur.execute(query, (product_code,))
                  result = cur.fetchone()

                  if result is None:
                        print('Product not found!')
                        return

                  product_id = result[0]

                  query = """
                        DELETE FROM cart_items
                        WHERE cart_id = %s AND product_id = %s
                  """
                  cur.execute(query, (cart_id, product_id))

                  if cur.rowcount > 0:
                        connection.commit()
                        print('The product has been deleted from your shopping cart!')
                  else:
                        print('This product is not in your shopping cart!')

            except Exception as e:
                  connection.rollback()
                  print(f'Error deleting product from cart: {e}')

            finally:
                  cur.close()
                  connection.close()


      def calculate_total(self, user_ID, discount=None):
            connection, cur = database_connection()
            try:
                  query = """
                        SELECT SUM(products.price * cart_items.quantity)
                        FROM shopping_carts
                        JOIN cart_items
                              ON shopping_carts.cart_id = cart_items.cart_id
                        JOIN products
                              ON cart_items.product_id = products.product_id
                        WHERE shopping_carts.customer_id = %s
                        AND shopping_carts.status = %s
                  """
                  cur.execute(query, (user_ID, 'CURRENT'))
                  result = cur.fetchone()

                  total = result[0] if result[0] is not None else 0

                  discounts = {
                        'OFF10': 0.10,
                        'OFF20': 0.20
                  }

                  if discount:
                        discount = discount.upper().strip()

                        if discount not in discounts:
                              print('The code is invalid!')
                              return None

                        discount_amount = total * discounts[discount]
                        total -= discount_amount
                        print('The discount has been calculated!')

                  return round(total, 2)

            except Exception as e:
                  print(f'Error calculating total: {e}')
                  return None

            finally:
                  cur.close()
                  connection.close()
            
      
     
      def show_cart(self, user_ID, cart_status='CURRENT'):
            connection, cur = database_connection()

            try:
                  query = """
                        SELECT
                              shopping_carts.cart_id,
                              products.model,
                              products.price,
                              products.code,
                              cart_items.quantity,
                              users.name,
                              users.family,
                              products.price * cart_items.quantity AS subtotal
                        FROM shopping_carts
                        JOIN cart_items
                              ON shopping_carts.cart_id = cart_items.cart_id
                        JOIN products
                              ON cart_items.product_id = products.product_id
                        JOIN sellers
                              ON products.seller_id = sellers.user_id
                        JOIN users
                              ON sellers.user_id = users.user_id
                        WHERE shopping_carts.customer_id = %s
                        AND shopping_carts.status = %s
                  """

                  cur.execute(query, (user_ID, cart_status))
                  user_cart = cur.fetchall()

                  if not user_cart:
                        print('Your shopping cart is empty!')
                        return

                  print(f'Your Shopping Cart ({cart_status}):')
                  print('-' * 35)

                  total = 0

                  for item in user_cart:
                        print(f'Cart ID: {item[0]}')
                        print(f'Model: {item[1]}')
                        print(f'Unit Price: {item[2]:,.0f}')
                        print(f'Code: {item[3]}')
                        print(f'Quantity: {item[4]}')
                        print(f'Seller: {item[5]} {item[6]}')
                        print(f'Subtotal: {item[7]:,.0f}')
                        print('-' * 35)

                        total += item[7]

                  print(f'Total Price: {total:,.0f}')

            except Exception as e:
                  print(f'Error displaying shopping cart: {e}')

            finally:
                  cur.close()
                  connection.close()


      def pay(self, user_ID):
            connection, cur = database_connection()

            try:                  
                  query = """
                        SELECT cart_id
                        FROM shopping_carts
                        WHERE customer_id = %s AND status = %s
                  """
                  cur.execute(query, (user_ID, 'CURRENT'))
                  result = cur.fetchone()

                  if result is None:
                        print('No current cart found!')
                        return

                  cart_id = result[0]

                  query = """
                        SELECT COUNT(*)
                        FROM cart_items
                        WHERE cart_id = %s
                  """
                  cur.execute(query, (cart_id,))
                  result = cur.fetchone()

                  if result[0] == 0:
                        print('Your shopping cart is empty!')
                        return

                  query = """
                        SELECT SUM(products.price * cart_items.quantity)
                        FROM cart_items
                        JOIN products
                        ON cart_items.product_id = products.product_id
                        WHERE cart_items.cart_id = %s
                  """
                  cur.execute(query, (cart_id,))
                  total = cur.fetchone()[0]

                  print(f'Your total is {total:.2f}')

                  confirmation = input(
                        'Do you want to confirm your purchase? (yes/no): '
                  ).strip().lower()

                  if confirmation != 'yes':
                        print('Purchase cancelled.')
                        return

                  query = """
                        SELECT inventory.product_id,
                              inventory.quantity,
                              cart_items.quantity,
                              products.status
                        FROM cart_items
                        JOIN inventory
                        ON cart_items.product_id = inventory.product_id
                        JOIN products
                        ON cart_items.product_id = products.product_id
                        WHERE cart_items.cart_id = %s
                        FOR UPDATE
                  """
                  cur.execute(query, (cart_id,))
                  items = cur.fetchall()

                  if not items:
                        print('No products found in your cart!')
                        connection.rollback()
                        return

                  for item in items:
                        product_id = item[0]
                        stock_quantity = item[1]
                        cart_quantity = item[2]
                        product_status = item[3]

                        if product_status != 'APPROVED':
                              connection.rollback()
                              print(
                                    f'Product {product_id} is no longer available!'
                              )
                              return

                        if stock_quantity < cart_quantity:
                              connection.rollback()
                              print(
                                    f'Not enough stock for product {product_id}!'
                              )
                              return

                  for item in items:
                        product_id = item[0]
                        cart_quantity = item[2]

                        query = """
                        UPDATE inventory
                        SET quantity = quantity - %s
                        WHERE product_id = %s
                        """
                        cur.execute(query, (cart_quantity, product_id))

                  query = """
                        UPDATE shopping_carts
                        SET status = %s
                        WHERE cart_id = %s AND status = %s
                  """
                  cur.execute(query, ('PAID', cart_id, 'CURRENT'))

                  if cur.rowcount != 1:
                        connection.rollback()
                        print('Could not complete the purchase!')
                        return

                  connection.commit()

                  print('Your purchase was completed successfully!')
                  print(f'Amount: {total:.2f}')
                  print('Your cart status is now PAID.')

            except Exception as e:
                  connection.rollback()
                  print(f'Error processing purchase: {e}')

            finally:
                  cur.close()
                  connection.close()

      def show_purchase_history(self, user_ID):
            connection, cur = database_connection()

            try:
                  query = """
                        SELECT
                        shopping_carts.cart_id,
                        products.code,
                        products.brand,
                        products.model,
                        cart_items.quantity,
                        products.price
                        FROM shopping_carts
                        JOIN cart_items
                        ON shopping_carts.cart_id = cart_items.cart_id
                        JOIN products
                        ON cart_items.product_id = products.product_id
                        WHERE shopping_carts.customer_id = %s
                        AND shopping_carts.status = %s
                        ORDER BY shopping_carts.cart_id DESC
                  """

                  cur.execute(query, (user_ID, 'PAID'))
                  results = cur.fetchall()

                  if not results:
                        print('You have not purchased anything yet!')
                        return

                  current_cart_id = None

                  for row in results:
                        cart_id = row[0]
                        product_code = row[1]
                        brand = row[2]
                        model = row[3]
                        quantity = row[4]
                        price = row[5]

                        if cart_id != current_cart_id:
                              current_cart_id = cart_id

                        print(f'\n{"=" * 40}')
                        print(f'Purchase ID: {cart_id}')
                        print('=' * 40)

                        print(f'Product code: {product_code}')
                        print(f'Brand: {brand}')
                        print(f'Model: {model}')
                        print(f'Quantity: {quantity}')
                        print(f'Current price per item: {price}')
                        print(f'Current subtotal: {price * quantity}')
                        print('-' * 40)

            except Exception as e:
                  print(f'Error showing purchase history: {e}')

            finally:
                  cur.close()
                  connection.close()