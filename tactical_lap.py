import streamlit as st
import pandas as pd
from datetime import datetime

# إعدادات الصفحة الأساسية لتناسب الهواتف
st.set_page_config(page_title="Tactical Tap", page_icon="📱", layout="centered")

# إضافة تصميم CSS لتكبير الأزرار وتنسيق القوائم لتبدو احترافية وسهلة اللمس
st.markdown("""
    <style>
    div.stButton > button:first-child {
        height: 85px;
        font-size: 18px;
        font-weight: bold;
        border-radius: 10px;
    }
    .definition-box {
        background-color: #1e293b;
        padding: 12px;
        border-radius: 8px;
        margin-bottom: 10px;
        border-right: 5px solid #3b82f6;
    }
    </style>
""", unsafe_allow_html=True)

# هيدر التطبيق
st.title("⚽ Tactical Tap")
st.subheader("Coach Hakim")
st.markdown("---")

# ميزة المساعدين: زر يفتح ويغلق لشرح المفاهيم التكتيكية ببساطة
with st.expander("📖 دليل المصطلحات التكتيكية للمساعدين (اضغط هنا للقراءة/الإغلاق)"):
    st.markdown("""
    💡 *عزيزي المساعد، يرجى قراءة هذه التعريفات بدقة قبل بدء رصد المباراة:*
    
    * *🟢 الفوز بالكرة الثانية (Winning Second Ball):* اضغط على هذا الزر عندما يسقط التنافس على كرة "مشتركة أو حائرة" في الهواء أو على الأرض (نتيجة تشتيت من مدافع أو تمريرة طولية) وتنجح منظومة فريقنا في استعادة الحيازة والسيطرة عليها قبل الخصم.
    
    * *🔵 التدرج الناجح بالكرة (Ball Progression):* اضغط على هذا الزر عندما ينجح فريقنا في نقل الكرة بشكل سليم من ثلث إلى ثلث أعلى في الملعب (مثلاً: الانتقال بالكرة بنجاح من ثلثنا الدفاعي إلى وسط الملعب، أو من وسط الملعب إلى الثلث الهجومي) سواء عبر تمريرة أمامية متقنة أو انطلاق ومراوغة لتجاوز خطوط الخصم.
    
    * *🔴 فقدان الكرة في ثلث دفاعي (Defensive Third Turnover):* اضغط على هذا الزر فوراً إذا خسر فريقنا حيازة الكرة (نتيجة تمريرة خاطئة، قطع من الخصم، أو ضغط عالي) في منطقتنا الدفاعية القريبة من مرمانا. هذا الموقف يمثل خطورة مباشرة على الفريق ويجب رصده بدقة.
    """)

st.write("") # مساحة فارغة للتنسيق

if 'events' not in st.session_state:
    st.session_state.events = []

# اختيار الشوط الحالي
match_half = st.radio("⏱️ حدد الشوط الحالي:", ["الشوط الأول", "الشوط الثاني"], horizontal=True)

def log_event(event_name):
    time_now = datetime.now().strftime("%H:%M:%S")
    st.session_state.events.append({
        "الشوط": match_half,
        "وقت الرصد": time_now,
        "الحدث التكتيكي": event_name
    })
    st.toast(f"تم تسجيل: {event_name} بنجاح!", icon="✅")

st.write("### 🔘 اضغط فوراً عند حدوث اللقطة في الملعب:")

if st.button("🟢 الفوز بالكرة الثانية", use_container_width=True):
    log_event("الفوز بالكرة الثانية")

if st.button("🔵 التدرج الناجح بالكرة", use_container_width=True):
    log_event("التدرج الناجح بالكرة")

if st.button("🔴 فقدان الكرة (ثلث دفاعي)", use_container_width=True):
    log_event("فقدان الكرة في ثلثنا الدفاعي")

st.markdown("---")
st.subheader("📊 لوحة البيانات المؤقتة")

if st.session_state.events:
    df = pd.DataFrame(st.session_state.events)
    st.dataframe(df, use_container_width=True)

    csv = df.to_csv(index=False).encode('utf-8-sig')
    
    st.download_button(
        label="📥 تحميل تقرير المباراة (CSV)",
        data=csv,
        file_name='team_match_events.csv',
        mime='text/csv',
        use_container_width=True
    )
    
    if st.button("🗑️ مسح البيانات (شوط جديد)", use_container_width=True):
        st.session_state.events = []
        st.rerun()
else:
    st.info("في انتظار بدء المباراة. لم يتم تسجيل أي أحداث حتى الآن.")