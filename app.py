import streamlit as st
import joblib

st.set_page_config(page_title="Product Recommendation", page_icon="🛍️", layout="wide")

popular_items = joblib.load("popular_items.pkl")
user_items = joblib.load("user_items.pkl")

st.title("🛍️ Smart Product Recommendation")
st.markdown("### E-ticaret Verileriyle Popüler Ürün Öneri Sistemi")
st.write("Kullanıcı ID'nizi girerek ürün önerilerini keşfedin.")

st.divider()

col1, col2 = st.columns(2)

with col1:
    user_id = st.number_input("👤 Kullanıcı ID", min_value=0, step=1)

with col2:
    st.metric("Toplam Popüler Ürün", len(popular_items))

if st.button("✨ Ürünleri Öner", use_container_width=True):

    seen = user_items[user_items["visitorid"] == user_id]["itemid"].unique()
    recommendations = popular_items.drop(seen, errors="ignore").head(10)

    st.divider()
    st.subheader("🎯 Önerilen Ürünler")

    if recommendations.empty:
        st.warning("Önerilecek ürün bulunamadı.")
    else:
        st.success(f"{len(recommendations)} ürün önerildi.")

        cols = st.columns(2)

        for i, (item_id, score) in enumerate(recommendations.items()):
            with cols[i % 2]:
                st.markdown(f"### 🛒 Ürün {item_id}")
                st.metric("Etkileşim Puanı", f"{score:.0f}")
                st.divider()

st.caption("Veri Kaynağı: Retailrocket | Yöntem: Popularity-Based Recommendation")