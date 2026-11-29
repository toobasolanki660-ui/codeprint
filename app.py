import streamlit as st
import difflib
import time

st.set_page_config(page_title="CodePrint", page_icon="🛡️", layout="centered")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }
.box { background: rgba(255,255,255,0.9); padding: 20px; border-radius: 15px; margin: 10px 0; }
</style>
""", unsafe_allow_html=True)

st.title("🛡️ CodePrint")
st.subheader("Every coder has a fingerprint")
st.write("See what the student's code actually did. Not just if it passed.")

st.markdown('<div class="box">', unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    st.write("**Student Code**")
    student_code = st.text_area("student", height=200, placeholder="yahan student ka code paste karo", label_visibility="collapsed")
with col2:
    st.write("**Original / Teacher Code**")
    teacher_code = st.text_area("teacher", height=200, placeholder="yahan original code", label_visibility="collapsed")

if st.button("🔍 Generate Execution Receipt"):
    if not student_code or not teacher_code:
        st.warning("Dono code paste karo!")
    else:
        similarity = difflib.SequenceMatcher(None, student_code, teacher_code).ratio() * 100
        
        st.markdown("### 🧾 Execution Receipt")
        st.write(f"**Lines:** {len(student_code.splitlines())}")
        st.write(f"**Similarity:** {similarity:.2f}%")
        st.write(f"**Time:** {time.strftime('%Y-%m-%d')}")
        
        if similarity > 80:
            st.error("❌ VERDICT: REJECTED - Possible ChatGPT / Copy")
        elif similarity > 50:
            st.warning("⚠️ VERDICT: REVIEW - Needs checking")
        else:
            st.success("✅ VERDICT: SAFE - Original Effort")
        
        st.balloons()

st.markdown('</div>', unsafe_allow_html=True)
st.caption("Built for FemHack 2026 - Online Tutor Track")
