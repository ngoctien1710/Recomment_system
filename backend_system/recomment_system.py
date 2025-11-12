import utils
import pandas as pd
import numpy as np
import read_data

def split_category(categorys):
    if isinstance(categorys, str):
        categorys = [categorys]
    category = set()
    for cate in categorys:
        parts = [c.strip() for c in cate.split('/')]
        for p in parts:
            category.add(p)
    return list(category)

def recomment_system_for_userbase(user_base, customers, reviews, products):
    productlist = read_data.read_product_data()
    category = split_category(productlist['category_en'])

    # Tạo DataFrame chứa tần suất loại sản phẩm cho từng khách hàng
    df = pd.DataFrame(columns=['id'] + category)

    for customer in customers:
        cus_review = {'id': customer.customerID}
        for cate in category:
            cus_review[cate] = 0

        for reID in customer.reviewID:
            proID = reviews.search_review_with_ID(reID).productID
            pro_types = products.search_product_with_ID(proID).productType
            list_pro_type = split_category(pro_types)
            for pro_type in list_pro_type:
                if pro_type in cus_review:
                    cus_review[pro_type] += 1

        df.loc[len(df)] = cus_review

    # Lấy vector của user_base
    base_row = df.loc[df['id'] == user_base.customerID].iloc[0]
    base_vec = base_row.drop('id').to_numpy()

    # Ma trận dữ liệu số
    df_array = df.drop('id', axis=1).to_numpy()

    # Tính cosine similarity
    cosine_values = (df_array @ base_vec) / (np.linalg.norm(base_vec) * np.linalg.norm(df_array, axis=1))

    # Thêm vào DataFrame để lọc dễ hơn
    df['similarity'] = cosine_values

    # Lấy chỉ các user có similarity > 0.9, trừ user_base
    similar_users = df[(df['similarity'] > 0.75) & (df['id'] != user_base.customerID)]

    # So sánh từng user này với user_base → lấy ra các category khác nhau
    base_noid = base_row.drop('id')

    diff_categories = set()
    for _, user_row in similar_users.iterrows():
        # Cột khác nhau
        diff_cols = base_noid.index[user_row.drop(['id', 'similarity']) != base_noid].tolist()
        diff_categories.update(diff_cols)

    # Trả về danh sách các category khác nhau (loại bỏ trùng)
    a = list(diff_categories)
    return a[: min(len(a), 5)]


