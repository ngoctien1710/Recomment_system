import sys
import os
import numpy as np
folder_utils_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "utils"))
if folder_utils_path not in sys.path:
    sys.path.append(folder_utils_path)
import preprocessing_token

def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

class Product:
    def __init__(self, productID, productName, price, productType):
        self.productID = productID
        self.productName = productName
        self.price = price
        self.productType = productType
        self.embedding = ''
        self.reviewID = []
    
class ProductList:
    def __init__(self):
        self.productlist = []

    def add_product(self, product):
        product.embedding = preprocessing_token.encode(product.productName)
        self.productlist.append(product)
        # 🔹 Tự động sắp xếp sau khi thêm từng sản phẩm
        self.sort_by_price_desc()

    def del_product(self, id):
        for idx, product in enumerate(self.productlist):
            if product.productID == id:
                del self.productlist[idx]
                break

    def search_product_with_ID(self, ID):
        for product in self.productlist:
            if product.productID == ID:
                return product
        return False

    def search(self, product_name, min_similarity=0.6):
        embedding_product_name = preprocessing_token.encode(product_name)
        similarity_list = []
        for product in self.productlist:
            sim = cosine_similarity(embedding_product_name, product.embedding)
            if sim >= min_similarity:
                similarity_list.append({
                    'id': product.productID,
                    'cosine_similarity': sim
                })
        similarity_list.sort(key=lambda x: x['cosine_similarity'], reverse=True)
        return similarity_list

    def add_product_from_dataframe(self, df):
        for d in df.values:
            product = Product(d[0], d[1], d[2], d[3])
            product.embedding = preprocessing_token.encode(d[1])
            self.productlist.append(product)
        # 🔹 Sau khi thêm xong hết thì mới sắp xếp lại theo giá
        self.sort_by_price_desc()
        print(f"Tổng số sản phẩm: {len(self.productlist)}")

    # 🔹 Hàm sắp xếp giảm dần theo giá
    def sort_by_price_desc(self):
        self.productlist.sort(key=lambda p: float(p.price), reverse=True)
