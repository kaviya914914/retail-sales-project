#!/usr/bin/env python
# coding: utf-8

# In[1]:




# In[2]:


import streamlit as st
import pandas as pd

# Load the CSV
df = pd.read_csv("cleaned_retail_sales.csv")

st.title("Retail Sales Assistant 🤖")

question = st.text_input("Ask a question:")

if question:
    q = question.lower()
    if "top product" in q:
        st.write(df.groupby("product")["total_revenue"].sum().sort_values(ascending=False).head(5))
    elif "top employee" in q:
        st.write(df.groupby("employee_name")["total_revenue"].sum().sort_values(ascending=False).head(5))
    elif "revenue by store" in q:
        st.write(df.groupby("store")["total_revenue"].sum())
    elif "bonus by department" in q:
        st.write(df.groupby("department")["total_bonus"].sum())
    else:
        st.write("Try: top product / top employee / revenue by store / bonus by department")


# In[ ]:




