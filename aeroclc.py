import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
# 1. إعدادات الصفحة وعنوان الموقع
st.set_page_config(page_title="UAV Aerodynamics", layout="centered")
st.title("🛩️ UAV Lift Calculator")
st.markdown(" (Angle of Attack).")
st.divider()

st.sidebar.header("⚙️  UAV Sitting")

# أداة التمرير (Slider) للسرعة والمساحة
v = st.sidebar.slider(" Velocity (m/s)", min_value=0, max_value=50, value=15)
s = st.sidebar.slider("Wing Area (m²)", min_value=0.5, max_value=5.0, value=2.0, step=0.1)
# حقل إدخال أرقام لكثافة الهواء (مضبوط على كثافة سطح البحر افتراضياً)
p = st.sidebar.number_input(" - Air Density (kg/m³)", value=1.225)

aoa = np.array([0, 5, 10, 15, 20]) # Angel of Attack
lc = aoa * 0.11                    #lift coffint
l = 0.5 * p * s * (v**2) * lc

# 4. عرض النتائج على الشاشة الرئيسية (الرسم البياني)
st.subheader("📈 Angel of Attack and lift force ")

# تجهيز الرسمة باستخدام Matplotlib
fig, ax = plt.subplots()
ax.plot(aoa, l, marker='o', color='b', linestyle='-', linewidth=2)
ax.set_title(f"Lift Force at Velocity = {v} m/s")
ax.set_xlabel("Angle of Attack (Degrees)")
ax.set_ylabel("Lift Force (Newtons)")
ax.grid(True, linestyle='--', alpha=0.6)
# عرض الرسمة في Streamlit
st.pyplot(fig)
# 5. عرض البيانات الخام في جدول
import pandas as pd
data = pd.DataFrame({
    "Angle of Attack degree": aoa,
    "Lift Coefficient (Cl)": lc,
    "Lift Force (N)": l
})

st.subheader("📊 Data Table")
st.dataframe(data, use_container_width=True)
