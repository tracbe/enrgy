import streamlit as st 
import joblib 

model = joblib.load('C:/Users/Pc SToRe/Desktop/f&y/energy/modelr.pkl')
scaler = joblib.load('C:/Users/Pc SToRe/Desktop/f&y/energy/sc (1).pkl')
label_day_name = joblib.load("C:/Users/Pc SToRe/Desktop/f&y/energy/le_Day_Name.pkl")
label_month_name = joblib.load("C:/Users/Pc SToRe/Desktop/f&y/energy/le_Month_Name.pkl")
label_season = joblib.load("C:/Users/Pc SToRe/Desktop/f&y/energy/le_Season.pkl")
label_source = joblib.load("C:/Users/Pc SToRe/Desktop/f&y/energy/le_Source.pkl")


Start_Hour = st.slider("Start_Hour:" , 0, 24)
End_Hour = st.slider("End_Hour:" , 0, 24)
Source = st.radio("Source:" , ["Wind" ,"Solar"])
Day_of_Year = st.slider("Day_of_Year" , 0, 365)
Day_Name = st.selectbox("Day_Name:" , ["Sunday","Saturday","Friday" ,"Thursday","Wednesday","Tuesday","Monday"])
Month_Name = st.selectbox("Month_Name:", ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"])
Season = st.selectbox("Season:" , ["Spring", "Summer", "Fall", "Winter"])


Source_le = label_source.transform([Source])[0]
Day_Name_le = label_day_name.transform([Day_Name])[0]
Month_Name_le = label_month_name.transform([Month_Name])[0]
Season_le = label_season.transform([Season])[0]


input_scale = scaler.transform([[Start_Hour,End_Hour,Source_le,Day_of_Year,Day_Name_le,Month_Name_le ,Season_le ]])

Production = model.predict(input_scale)

st.success(Production )


