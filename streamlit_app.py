import streamlit as st
import google.generativeai as genai
import os

# 1. إعداد الاتصال بـ Gemini (تأكد من وضع المفتاح في Secrets كما شرحنا)
try:
    api_key = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=api_key)
except:
    st.error("خطأ: لم يتم العثور على مفتاح API. يرجى إضافته في إعدادات Streamlit Secrets.")

# 2. تصميم الواجهة (نفس تصميمك الجميل)
st.set_page_config(page_title="إمبراطورية سعيد ماركت", layout="centered")

st.title("🚀 إمبراطورية \"سعيد ماركت\" | رؤية مدروسة وذكاء اصطناعي عابر للحدود 🌍")
st.write("### مرحباً بكم في مستقبل التسويق الرقمي")

# عرض صورتك الشخصية
# ملاحظة: تأكد أن رابط الصورة يعمل أو استبدله برابط الصورة الجديد
st.image("https://raw.githubusercontent.com/saeed-market-ads/Saeed-market-ads/main/1000171721.jpg", caption="مطوّر النظام - (SaeedMarketAds) سعيد ماركت")

st.markdown("---")
st.write("### 🤖 (Saeed DataBot) المساعد الذكي")
st.write("يقوم البوت بمهام تحليل البيانات، توليد الردود التفاعلية، والإجابة على الاستفسارات.")

# 3. إضافة مربع الدردشة الخاص بـ Gemini
st.subheader("💬 استشر ذكاء سعيد ماركت الاصطناعي")
user_input = st.text_input("كيف يمكنني مساعدتك في مشروعك اليوم؟", placeholder="اكتب سؤالك هنا...")

if user_input:
    with st.spinner("جاري تحليل طلبك عبر Gemini..."):
        try:
            model = genai.GenerativeModel('gemini-1.5-flash')
            # إعطاء "شخصية" للبوت ليعرف أنه يعمل لصالح سعيد ماركت
            chat_session = model.start_chat(history=[])
            prompt = f"أنت المساعد الذكي لمشروع سعيد ماركت (SaeedMarket). أجب على هذا السؤال بذكاء واحترافية: {user_input}"
            
            response = chat_session.send_message(prompt)
            
            # عرض رد جمني في صندوق متميز
            st.info(f"**رد المساعد الذكي:** \n\n {response.text}")
            
        except Exception as e:
            st.error(f"عذراً، حدثت مشكلة تقنية: {str(e)}")

# 4. قسم الصوت (الذي ظهر في صورتك)
st.markdown("---")
st.write("### الاستماع إلى المساعد الصوتي")
st.write("صوت الترحيب:")
st.audio("https://www.w3schools.com/html/horse.ogg") # استبدل بروابط ملفاتك الصوتية الفعلية
