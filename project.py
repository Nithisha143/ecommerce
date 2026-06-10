class Product:
    def __init__(self,id,name,price,rating):
        self.id = id
        self.name = name
        self.price = price
        self.rating = rating

class User:
    def __init__(self):
        self.products = []

    def add_product(self):
        id = int(input('Enter Product ID: ')) # 5

        for p in self.products:
            if p.id == id:
                print('Product with this is already Exist!')
                return
        name = input('Enter Product Name: ')
        price = int(input('Enter Product Price: '))
        rating = float(input('Enter Product Rating: '))
        product = Product(id,name,price,rating)
        self.products.append(product)
        print('Product Added Successfully..!')

    def delete_product(self):
        if len(self.products) == 0:
            print('Cart is Empty!')
            return
        
        id = int(input('Enter Product ID: ')) # 2

        for p in self.products:
            if p.id == id: # [1,2,3,4] = 5
                self.products.remove(p)
                print('Item Removed from cart successfully!')
                return
        print('Product with this ID is not found!')

    def show_all_products(self):
        if len(self.products) == 0:
            print('Cart is Empty!')
            return
        
        print('-'*40)
        print('|  ID  |  NAME  |  PRICE  |  RATING  |')
        print('-'*40)
        for p in self.products:
            print(f'|  {p.id}  |  {p.name}  |  {p.price}  |  {p.rating}  |')
        print('-'*40)  

    def search_product(self):
        if len(self.products) == 0:
            print('Cart is Empty!')
            return
        
        id = int(input('Enter Product ID: ')) # 1

        for p in self.products:
            if p.id == id:
                print('-'*40)
                print('|  ID  |  NAME  |  PRICE  |  RATING  |')
                print('-'*40)
                print(f'|  {p.id}  |  {p.name}  |  {p.price}  |  {p.rating}  |')
                print('-'*40)
                return
        print('Product is Not Found!')
    
    def update_product(self):
        if len(self.products) == 0:
            print('Cart is Empty!')
            return
        
        id = int(input('Enter Product ID: '))

        for p in self.products:
            if p.id == id:
                print('SELECT -> 1 TO UPDATE NAME')
                print('SELECT -> 2 TO UPDATE PRICE')
                print('SELECT -> 3 TO UPDATE RATING')
                print('SELECT -> 4 TO UPDATE ALL')

                choice = int(input('Enter your choice: '))

                match choice:
                    case 1:
                        new_name = input('Enter Product Name: ')
                        p.name = new_name
                        print('New Name Updated Successfully!')
                        return
                    case 2:
                        new_price = int(input('Enter Product Price: '))
                        p.price = new_price
                        print('New Price Updated Successfully!')
                        return
                    case 3:
                        new_rating = float(input('Enter Product Rating: '))
                        p.rating = new_rating
                        print('New Rating Updated Successfully!')
                        return
                    case 4:
                        new_name = input('Enter Product Name: ')
                        new_price = int(input('Enter Product Price: '))
                        new_rating = float(input('Enter Product Rating: '))
                        p.name,p.price,p.rating = new_name,new_price,new_rating
                        print('Updated all features Successfully!')
                        return
                    case _:
                        print('Invalid choice, Try again!')
                        return
        print('Product Not Found!')

    def sort_price(self):
        if len(self.products) == 0:
            print('Cart is Empty!')
            return
        
        self.products.sort(key=lambda p:p.price,reverse=False)
        self.show_all_products()
        print('Product Prices are sorted from Low -> High!')
    
    def sort_rating(self):
        if len(self.products) == 0:
            print('Cart is Empty!')
            return
        
        self.products.sort(key=lambda p:p.rating,reverse=True)
        self.show_all_products()
        print('Product Ratings are sorted from High -> Low!')


print('<========== WELCOME TO PRODUCT MANAGEMENT SYSTEM ==========>')

user = User()

while True:
    print('\nSELECT -> 1 TO ADD PRODUCT')
    print('SELECT -> 2 TO DELETE PRODUCT')
    print('SELECT -> 3 TO VIEW ALL PRODUCTS')
    print('SELECT -> 4 TO SEARCH PRODUCT')
    print('SELECT -> 5 TO UPDATE PRODUCT')
    print('SELECT -> 6 TO SORT PRODUCT PRICE')
    print('SELECT -> 7 TO SORT PRODUCT RATING')
    print('SELECT -> 8 TO EXIT FROM THE APP!')

    choice = int(input('Enter your choice: '))

    match choice:
        case 1: user.add_product()
        case 2: user.delete_product()
        case 3: user.show_all_products()
        case 4: user.search_product()
        case 5: user.update_product()
        case 6: user.sort_price()
        case 7: user.sort_rating()
        case 8:
            print('THANK YOU,VISIT AGAIN!')
            break
        case _:
            print('Invalid Choice, Try again..!')