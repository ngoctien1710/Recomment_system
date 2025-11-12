import utils
import customer, product, review
import read_data
import recomment_system


product_dataframe = read_data.read_product_data()
customer_dataframe = read_data.read_customer_data()
review_dataframe = read_data.read_review_data()

Products = product.ProductList()
Products.add_product_from_dataframe(product_dataframe)
Customers = customer.CustomerList()
Customers.add_customer_from_dataframe(customer_dataframe)
Reviews = review.ReviewList(Customers, Products)
Reviews.add_review_from_dataframe(review_dataframe)
a = recomment_system.recomment_system_for_userbase(Customers.customerlist[0], Customers.customerlist, Reviews, Products)
print(a)