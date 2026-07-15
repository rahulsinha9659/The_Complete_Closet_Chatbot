import streamlit as st
st.set_page_config(page_title="The Complete Closet",page_icon="🌸")
st.markdown("""<style>
.stApp{background:linear-gradient(rgba(255,250,252,.90),rgba(255,245,249,.94)),radial-gradient(circle at 10% 15%,#f3c6d8 0 8%,transparent 9%),radial-gradient(circle at 90% 25%,#ead1dc 0 10%,transparent 11%);}
.block-container{max-width:850px}.hero{text-align:center;padding:25px;border-radius:24px;background:rgba(255,255,255,.75);border:1px solid #ead1dc;box-shadow:0 8px 25px #00000012}.hero h1{color:#6b2948}
div[data-testid="stChatMessage"]{background:rgba(255,255,255,.8);border:1px solid #efd9e3;border-radius:18px}
.stButton>button{border-radius:18px}
</style>""",unsafe_allow_html=True)
st.markdown("""<div class="hero"><div style="font-size:40px">🌸 👗 🌸</div><h1>The Complete Closet</h1><p><b>Everything under one roof.</b></p><p>Designing • Matching • Custom Stitching • Complete Finishing</p><p>✨ Beautifully customized and provided at the earliest possible time.</p></div>""",unsafe_allow_html=True)

def reply(q):
 q=q.lower()
 if any(x in q for x in ["hello","hi","hey"]): return "🌸 Welcome to **The Complete Closet**! How may I help you?"
 if any(x in q for x in ["where","location","located","address"]): return "📍 We are located in **Raipur, Chhattisgarh, India**."
 if any(x in q for x in ["time","timing","open","close","hours"]): return "🕚 We are open from **11:00 AM to 9:30 PM**."
 if any(x in q for x in ["stitch","sew","outfit","dress"]): return "🧵 We provide customized stitching for a wide range of outfits—from design planning to stitching and final finishing."
 if any(x in q for x in ["custom","design"]): return "✨ **Complete customization is available.** Bring your fabric and ideas, and we help transform them into a finished outfit."
 if any(x in q for x in ["match","fabric","thread","material","colour","color","palette"]): return "🎨 We provide **A-to-Z matching assistance** with colour palettes, matching fabrics, threads, and other materials required for your outfit."
 if any(x in q for x in ["fast","early","earliest","urgent","delivery","ready"]): return "⚡ Our speciality is completing your customized outfit **at the earliest possible time**. The exact time depends on the design and customization required."
 if any(x in q for x in ["service","provide","everything"]): return "👗 Everything is available under one roof: **design guidance, colour and fabric matching, material assistance, custom stitching, and complete finishing**."
 if any(x in q for x in ["thank","bye"]): return "💐 Thank you for visiting **The Complete Closet**. We look forward to creating something beautiful for you!"
 return "🌷 Sorry, I didn't understand that. Please ask about **location, timings, stitching, customization, matching materials, services, or delivery**."

st.subheader("💬 Boutique Customer Support")
prompts=[("📍 Location","Where is the boutique located?"),("🕚 Timings","What are the timings?"),("🧵 Stitching","What do you stitch?"),("✨ Customization","Is customization available?"),("🎨 Matching","Do you provide matching materials?"),("⚡ Delivery","How soon can my outfit be ready?")]
cols=st.columns(3); selected=None
for i,(label,p) in enumerate(prompts):
 with cols[i%3]:
  if st.button(label,use_container_width=True): selected=p
if "messages" not in st.session_state:
 st.session_state.messages=[{"role":"assistant","content":"🌸 Welcome to **The Complete Closet** — where everything for your customized outfit is provided under one roof. How may I assist you today?"}]
for m in st.session_state.messages:
 with st.chat_message(m["role"]): st.markdown(m["content"])
typed=st.chat_input("Ask about services, timings, location, customization...")
prompt=selected or typed
if prompt:
 st.session_state.messages.append({"role":"user","content":prompt})
 st.session_state.messages.append({"role":"assistant","content":reply(prompt)})
 st.rerun()
