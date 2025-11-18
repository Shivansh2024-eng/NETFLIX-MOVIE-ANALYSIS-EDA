#!/usr/bin/env python
# coding: utf-8

# In[2]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# In[4]:


df = pd.read_csv('mymoviedb.csv', lineterminator = '\n')


# In[5]:


df.head()


# In[15]:


df.info()


# In[9]:


df['Genre'].head()


# In[11]:


df.duplicated().sum()


# In[12]:


df.describe()


# ## Exploration Data summary
# 

# * We have a dataframe consisting of 9827 rows and 9 columns.
# * No NaNs or Duplicate values.
# * Release_date column needs to be casted into date and to extract only the year value.
# * there are some column(Overview,Original language and poster -URl)  drop the data because it is not use.
# * there is noticable outliers in popularity ccolumn
# * vote_average better be categorised for proper analysis.
# * Genre column has comma saperated values and white spaces that needs to be handle and casted into category Exploration Summary.
# 

# In[13]:


df.head()


# In[14]:


df['Release_Date']= pd.to_datetime(df['Release_Date'])
print(df['Release_Date'].dtypes) # convert the date and time datatypes


# In[16]:


df['Release_Date']=df['Release_Date'].dt.year
df['Release_Date'].dtypes        # convert the year integer


# In[17]:


df.head()


# ## Dropping the columns

# In[18]:


cols=['Overview','Original_Language', 'Poster_Url']


# In[19]:


df.drop(cols,axis=1, inplace= True)
df.columns


# In[20]:


df.head()


# # Categorizing vote_average  column

# We would cut the vote_Average values and make 4 categories popular, average, below avg, not popular to describe it more using categorize_col()function provided above.

# In[25]:


# we are create  the user define function

def categorize_col(df, col, labels):

    edges = [
        df[col].describe()['min'],
        df[col].describe()['25%'],
        df[col].describe()['50%'],
        df[col].describe()['75%'],
        df[col].describe()['max']
    ]

    df[col] = pd.cut(df[col], edges, labels=labels, duplicates='drop')
    return df
       # the cut is the fuction which are help the categorization 


# In[26]:


labels = ['not_popular' , 'below_avg' , 'average' , 'popular']
categorize_col(df, 'Vote_Average' , labels)

df['Vote_Average'].unique()


# In[27]:


df.head()


# In[28]:


df['Vote_Average'].value_counts()


# In[29]:


df.dropna(inplace=True)
df.isna().sum()


# In[30]:


df.head()


# # We'd split genres into a list and then explode our dataframe to have only one genre per row for each movie

# In[32]:


df['Genre']= df['Genre'].str.split(', ')
df=df.explode('Genre').reset_index(drop =True)
df.head()


# In[33]:


# casting col into category

df['Genre']= df['Genre'].astype('category')# astype is a function which help the categorize the col.
df['Genre'].dtypes


# In[34]:


df.info()


# In[36]:


df.nunique() #this is show the how many unique values


# In[37]:


df.head()


# # Data visualization

# In[38]:


sns.set_style('whitegrid')# seaborn libraries 


# ## What is the most frequent genre of movies released on Netflix?
# 

# In[39]:


df['Genre'].describe()


# In[40]:


# the cat plot use the show the categorise values 
sns.catplot(y='Genre', data =df, kind= 'count',
           order = df['Genre'].value_counts().index,
           color= '#4287f5')
plt.title('Genre column Distribution')
plt.show()


# # Which has highest votes in vote avg column?

# In[42]:


df.head()


# In[44]:


sns.catplot(y='Vote_Average', data = df, kind ='count',
           order =df['Vote_Average'].value_counts().index,
            color = '#4287f5')
plt.title('Votes distribution')
plt.show()


# # What movie got the highest popularity? what's  its genre?

# In[45]:


df[df['Popularity'] == df['Popularity'].max()]


# ## What movie got the lowest popularity? What's its genre?

# In[46]:


df[df['Popularity'] == df['Popularity'].min()]


# # What year has the most filmmed movies?

# In[50]:


df['Release_Date'].hist()
plt.title('Release Date column Distribution')
plt.show()


# # Conclusion
# 
# Q1: What is the most frequent genre in the dataset?
# 
# Drama genre is the most frequent genre in our dataset and has appeared more than 14% of the times among 19 other genres.
# 
# Q2: What genres has highest votes?
# 
# we have 25.5% of our dataset with popular vote (6520 rows). Drama again gets the highest popularity among fans by being having more than 18.5% movies
# 
# Q3: What movie got the highest popularity? what's its genre?
# 
# Spider-Man: No Way Home has the highest popularity rate in our dataset and it has genres of Action, Adventure and Sience Fiction.
# 
# Q4: What movie got the lowest popularity? what's its genre?
# 
# The united states, thread' has the highest lowest rate in our dataset and it has genres of music, drama, 'war',  and sci-fi.
# 
# Q5: Which year has the most filmmed movies?"
# 
# year 2020 has the highest filmming rate in our dataset.

# In[ ]:




