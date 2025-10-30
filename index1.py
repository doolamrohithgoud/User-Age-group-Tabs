
import streamlit as st

tab1,tab2 = st.tabs(["Age Groups","Names"])

with tab1:
    
    st.header("👥 Users According to Age Groups")

   
    sidebar = st.sidebar
    with sidebar:
        st.markdown("### 🎚️ Choose an Age Group")
        header = st.radio('Age Groups 🕒', ['1–25', '26–50', '51–75', '76–100'])
        
        values= [
    
    {"name": "Aarav", "age": 18, "gender": "Male", "age_group": "1-25"},
    {"name": "Priya", "age": 22, "gender": "Female", "age_group": "1-25"},
    {"name": "Rahul", "age": 24, "gender": "Male", "age_group": "1-25"},
    {"name": "Sneha", "age": 19, "gender": "Female", "age_group": "1-25"},
    {"name": "Kiran", "age": 25, "gender": "Male", "age_group": "1-25"},

    
    {"name": "Vikram", "age": 30, "gender": "Male", "age_group": "26-50"},
    {"name": "Meera", "age": 35, "gender": "Female", "age_group": "26-50"},
    {"name": "Raj", "age": 40, "gender": "Male", "age_group": "26-50"},
    {"name": "Pooja", "age": 45, "gender": "Female", "age_group": "26-50"},
    {"name": "Amit", "age": 50, "gender": "Male", "age_group": "26-50"},

    
    {"name": "Karthik", "age": 55, "gender": "Male", "age_group": "51-75"},
    {"name": "Anjali", "age": 60, "gender": "Female", "age_group": "51-75"},
    {"name": "Rajesh", "age": 65, "gender": "Male", "age_group": "51-75"},
    {"name": "Lakshmi", "age": 70, "gender": "Female", "age_group": "51-75"},
    {"name": "Sundar", "age": 75, "gender": "Male", "age_group": "51-75"},

    
    {"name": "Suresh", "age": 80, "gender": "Male", "age_group": "76-100"},
    {"name": "Kamala", "age": 85, "gender": "Female", "age_group": "76-100"},
    {"name": "Mohan", "age": 90, "gender": "Male", "age_group": "76-100"},
    {"name": "Leela", "age": 95, "gender": "Female", "age_group": "76-100"},
    {"name": "Raman", "age": 100, "gender": "Male", "age_group": "76-100"},
    ]
        
    for i in values:
        if header=='1–25' and i['age_group']=='1-25':
            st.dataframe(i)
        if header=='26–50' and i['age_group']=='26-50':
            st.dataframe(i)
        if header=='51–75' and i['age_group']=='51-75':
            st.dataframe(i)
        if header=='76–100' and i['age_group']=='76-100':
            st.dataframe(i) 

with tab2:
    st.header("👥 Users According to Names")

    
    sidebar = st.sidebar
    with sidebar:
        st.markdown("### 🎚️ Choose a Name")
        name_header = st.radio('Names 😊',
         [
             'Aarav', 'Priya', 'Rahul', 'Sneha', 'Kiran',
          'Vikram', 'Meera', 'Raj', 'Pooja', 'Amit',
         'Karthik', 'Anjali', 'Rajesh', 'Lakshmi', 'Sundar',
         'Suresh', 'Kamala', 'Mohan', 'Leela', 'Raman'
         ])                                                                   
        
        
    
        name_values = [
             {"name": "Aarav", "age": 18, "gender": "Male", "age_group": "1-25"},
    {"name": "Priya", "age": 22, "gender": "Female", "age_group": "1-25"},
    {"name": "Rahul", "age": 24, "gender": "Male", "age_group": "1-25"},
    {"name": "Sneha", "age": 19, "gender": "Female", "age_group": "1-25"},
    {"name": "Kiran", "age": 25, "gender": "Male", "age_group": "1-25"},

    
    {"name": "Vikram", "age": 30, "gender": "Male", "age_group": "26-50"},
    {"name": "Meera", "age": 35, "gender": "Female", "age_group": "26-50"},
    {"name": "Raj", "age": 40, "gender": "Male", "age_group": "26-50"},
    {"name": "Pooja", "age": 45, "gender": "Female", "age_group": "26-50"},
    {"name": "Amit", "age": 50, "gender": "Male", "age_group": "26-50"},

    
    {"name": "Karthik", "age": 55, "gender": "Male", "age_group": "51-75"},
    {"name": "Anjali", "age": 60, "gender": "Female", "age_group": "51-75"},
    {"name": "Rajesh", "age": 65, "gender": "Male", "age_group": "51-75"},
    {"name": "Lakshmi", "age": 70, "gender": "Female", "age_group": "51-75"},
    {"name": "Sundar", "age": 75, "gender": "Male", "age_group": "51-75"},

    
    {"name": "Suresh", "age": 80, "gender": "Male", "age_group": "76-100"},
    {"name": "Kamala", "age": 85, "gender": "Female", "age_group": "76-100"},
    {"name": "Mohan", "age": 90, "gender": "Male", "age_group": "76-100"},
    {"name": "Leela", "age": 95, "gender": "Female", "age_group": "76-100"},
    {"name": "Raman", "age": 100, "gender": "Male", "age_group": "76-100"},
    ]
for j in name_values:
    if name_header==j['name']:
        st.dataframe(j) 