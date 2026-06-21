import streamlit as st
import pandas as pd

from recommender import prepare_features, recommend_services, assign_match_quality
from explanation import generate_explanation

st.title("ML-Powered Service Recommendation System")

df = pd.read_csv("data/cleaned_services.csv")
encoded_features, encoder = prepare_features(df)

business = st.selectbox("Business Type", df["Target_Business_Type"].unique())
budget = st.selectbox("Budget", df["Price_Category"].unique())
language = st.selectbox("Language", df["Language_Support"].unique())
location = st.selectbox("Location", df["Location_Area"].unique())

if st.button("Get Recommendations"):
    user_input = {
        "Target_Business_Type": business,
        "Price_Category": budget,
        "Language_Support": language,
        "Location_Area": location
    }

    results = recommend_services(user_input, df, encoded_features, encoder)

    for _, row in results.iterrows():
        st.subheader(row["Service_Name"])
        st.write("Match Score:", round(row["match_score"], 2))
        st.write("Match Quality:", assign_match_quality(row["match_score"]))
        st.write(generate_explanation(row, user_input))
