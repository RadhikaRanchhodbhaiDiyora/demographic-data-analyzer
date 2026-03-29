#!/usr/bin/env python
# coding: utf-8

# In[22]:


import pandas as pd

# Load data from URL
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.data"

df = pd.read_csv(url, header=None)

# Add column names
df.columns = [
    "age", "workclass", "fnlwgt", "education", "education-num",
    "marital-status", "occupation", "relationship", "race",
    "sex", "capital-gain", "capital-loss", "hours-per-week",
    "native-country", "salary"
]

# IMPORTANT CLEANING (fixes your error)
df["education"] = df["education"].str.strip()
df["salary"] = df["salary"].str.strip()
df["sex"] = df["sex"].str.strip()
df["race"] = df["race"].str.strip()
df["native-country"] = df["native-country"].str.strip()
df["occupation"] = df["occupation"].str.strip()

# 1. Race count
race_count = df["race"].value_counts()

# 2. Average age of men
average_age_men = round(df[df["sex"] == "Male"]["age"].mean(), 1)

# 3. % with Bachelor's degree
percentage_bachelors = round(
    (df[df["education"] == "Bachelors"].shape[0] / df.shape[0]) * 100,
    1
)

# 4. Higher / lower education groups
higher_education = df[df["education"].isin(["Bachelors", "Masters", "Doctorate"])]
lower_education = df[~df["education"].isin(["Bachelors", "Masters", "Doctorate"])]

# 5. % rich (higher education)
higher_education_rich = round(
    (higher_education[higher_education["salary"] == ">50K"].shape[0] /
     len(higher_education)) * 100,
    1
)

# 6. % rich (lower education)
lower_education_rich = round(
    (lower_education[lower_education["salary"] == ">50K"].shape[0] /
     len(lower_education)) * 100,
    1
)


# In[23]:


# 7. Minimum hours per week
min_work_hours = df["hours-per-week"].min()


# In[24]:


# 8. % of min workers earning >50K
min_workers = df[df["hours-per-week"] == min_work_hours]

rich_percentage = round(
    (min_workers[min_workers["salary"] == ">50K"].shape[0] /
     len(min_workers)) * 100,
    1
)


# In[25]:


# 9. Country with highest % earning >50K
country_stats = (
    df[df["salary"] == ">50K"]["native-country"].value_counts() /
    df["native-country"].value_counts()
) * 100

highest_earning_country = country_stats.idxmax()
highest_earning_country_percentage = round(country_stats.max(), 1)


# In[26]:


# 10. Top occupation in India for >50K
top_IN_occupation = (
    df[(df["native-country"] == "India") &
       (df["salary"] == ">50K")]["occupation"]
    .value_counts()
    .idxmax()
)


# In[ ]:





# In[ ]:





# In[ ]:




