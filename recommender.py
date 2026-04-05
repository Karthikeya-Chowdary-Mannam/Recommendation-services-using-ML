import pandas as pd
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics.pairwise import cosine_similarity

def prepare_features(df):
    encoder = OneHotEncoder(sparse_output=False)

    features = df[
        ["Target_Business_Type",
         "Price_Category",
         "Language_Support",
         "Location_Area"]
    ]

    encoded_features = encoder.fit_transform(features)
    return encoded_features, encoder


def recommend_services(user_input, df, encoded_features, encoder):
    user_df = pd.DataFrame([user_input])
    user_vector = encoder.transform(user_df)

    scores = cosine_similarity(user_vector, encoded_features)[0]
    df["match_score"] = scores

    return df.sort_values(by="match_score", ascending=False).head(3)


def assign_match_quality(score):
    return "High" if score > 0.75 else "Medium"