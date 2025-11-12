import pandas as pd

def read_product_data():
    data = pd.read_csv('/home/tien/my_project/CTDL-GT2/data/products_dataset.csv')
    return data

def read_customer_data():
    data = pd.read_csv('/home/tien/my_project/CTDL-GT2/data/customers_dataset.csv')
    return data

def read_review_data():
    data = pd.read_csv('/home/tien/my_project/CTDL-GT2/data/reviews_dataset.csv')
    return data
