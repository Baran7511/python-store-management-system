from pymongo import MongoClient
from database import database_connection

client = MongoClient("mongodb://localhost:27017")

db = client["store_db"]

comments_collection = db["comments"]

def add_comment(customer_id):
    connection, cur = database_connection()

    try:
        product_code = input('Enter the product code: ').strip()

        query = """
            SELECT product_id
            FROM products
            WHERE code = %s AND status = %s
        """
        cur.execute(query, (product_code, 'APPROVED'))
        product = cur.fetchone()

        if product is None:
            print('Product not found or not available!')
            return

        product_id = product[0]

        query = """
            SELECT 1
            FROM shopping_carts
            JOIN cart_items
                ON shopping_carts.cart_id = cart_items.cart_id
            WHERE shopping_carts.customer_id = %s
                AND shopping_carts.status = %s
                AND cart_items.product_id = %s
            LIMIT 1
        """
        cur.execute(query, (customer_id, 'PAID', product_id))

        if cur.fetchone() is None:
            print('You can only comment on products you have purchased!')
            return

        existing_comment = comments_collection.find_one({
            'customer_id': customer_id,
            'product_code': product_code
        })

        if existing_comment:
            print('You have already commented on this product!')
            return

        comment_text = input('Write your comment: ').strip()

        if not comment_text:
            print('Comment cannot be empty!')
            return

        while True:
            try:
                rating = int(input('Enter a rating (1-5): '))

                if 1 <= rating <= 5:
                    break

                print('Rating must be between 1 and 5!')

            except ValueError:
                print('Please enter a valid integer!')

        comments_collection.insert_one({
            'product_code': product_code,
            'customer_id': customer_id,
            'comment': comment_text,
            'rating': rating
        })

        print('Your comment has been submitted successfully!')

    except Exception as e:
        print(f'Error adding comment: {e}')

    finally:
        cur.close()
        connection.close()

def show_comments():
    product_code = input('Enter the product code: ').strip()

    try:
        query = {
            'product_code': product_code
        }

        comments = comments_collection.find(query)

        if comments_collection.count_documents(query) == 0:
            print('No comments have been submitted for this product yet.')
            return

        print(f'\nComments for {product_code}:\n')

        for comment in comments:
            print(f"Customer ID: {comment['customer_id']}")
            print(f"Rating: {comment['rating']}/5")
            print(f"Comment: {comment['comment']}")
            print('-' * 40)

    except Exception as e:
        print(f'Error showing comments: {e}')