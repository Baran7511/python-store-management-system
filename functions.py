
from colorama import Fore
#BLACK, RED, GREEN, YELLOW, BLUE, MAGENTA(pink), CYAN(blue), WHITE#
from oop import *
from database_funcs import *
from comments import *

def main_list():
      print(Fore.MAGENTA + "Welcome!")
      chose = input((Fore.YELLOW + 'Please chose your role: \n'       
      '1. customer \n' 
      '2. seller \n'
      '3. admin\n' 
      '4. exit\n'
      'your choice: '+ Fore.RESET)).strip()
      return chose

def entrance():
            ch = input(Fore.CYAN + '    please chose:\n'     
            '                   1.sign up\n'
            '                   2.log in\n'
            '                     3.back to the main menue\n' + Fore.RESET)    
            return ch

def customer_menu(user_ID): 
     cart = Shopping_cart(user_ID)
     while True:
          ch = input(Fore.YELLOW +'    Do you want to: \n'
            '     1.show products\n'
            '     2.search a product\n'
            '     3.Show shppping cart\n'
            '     4.Pay\n'
            '     5.Add a comment\n'
            '     6.View product comments\n'
            '     7. View purchase history\n  '
            '     8.back to the main menu' + Fore.RESET + '\n')
          if ch == '1':
               show_products(user_ID)
          elif ch == '2':
               search_product()  
          elif ch == '3':
               cart.show_cart(user_ID)    
          elif ch == '4':
               total = cart.calculate_total(user_ID)
               print(f'You have to pay {total} 💵')
               cart.pay(user_ID)
          elif ch == '5':
               add_comment(user_ID)  
          elif ch == '6':
               show_comments() 
          elif ch == '7':
               cart.show_purchase_history(user_ID)            
          elif ch == '8':
               return 

def seller_menu(user_ID, user_type):
          while True:
               ch = input(Fore.YELLOW + f'      Dear {user_type}, please chose:\n'
                              '       1.Add products\n'
                              '       2.Delete products\n'
                              '       3.Edit a product\n'
                              '       4.Back to the main menu' + Fore.RESET)
               if ch == '1':
                    product_type = product_kinds()
                    if product_type:
                         add_product(user_ID, product_type)
               elif ch == '2':
                    delete_product(user_ID)     
               elif ch == '3':
                    edit_product(user_ID)
               elif ch == '4':
                    return          

def admin_menue(user_ID):
     while True:
          ch = input(Fore.YELLOW + '    What do you wanna do? \n'
          '     1.PRODUCTS \n'
          '     2.ADMINS \n'
          '     3.Back to the main menu'
          ' your choice:' + Fore.RESET)    
          if ch == '1':  
               product_type = product_kinds()
               admin = Admin()
               admin.review_products(product_type)                    
          elif ch == '2':
               if user_ID == '10':
                    admin = Admin()
                    admin.review_admins()  
               else:
                     print('🚨YOU DO NOT HAVE ACCESS TO THIS SECTION!')

          elif ch == '3':
               return
          else:
               print(Fore.RED + 'Invalid choice! please try again.' + Fore.RESET)                      