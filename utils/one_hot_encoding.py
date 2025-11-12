from sklearn.preprocessing import OneHotEncoder

def OneHot(df):
    encode = OneHotEncoder()
    df = encode.fit_transform(df)
    return df