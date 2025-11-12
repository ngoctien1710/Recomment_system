
class Review():
    def __init__(self, reviewID, customerID, productID, reviewRank):
        self.reviewID = reviewID
        self.customerID = customerID
        self.productID = productID
        self.reviewRank = reviewRank

class ReviewList:
    def __init__(self, customers, products):
        self.customers = customers
        self.products = products
        self.reviewlist = []
    def add_review(self, review):
        self.reviewlist.append(review)
    def search_review_with_ID(self, ID):
        for review in self.reviewlist:
            if (review.reviewID == ID): return review
        return False
    def add_review_from_dataframe(self, df):
        for d in df.values:
            review = Review(d[0], d[1], d[2], d[3])
            self.add_review(review)
            if self.customers.search_customer_with_ID(d[1]) != False:
                self.customers.search_customer_with_ID(d[1]).reviewID.append(d[0])
            if self.products.search_product_with_ID(d[2]) != False:
                self.products.search_product_with_ID(d[2]).reviewID.append(d[0])
        
