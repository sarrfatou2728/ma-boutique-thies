import streamlit as st

st.title("Ma Boutique Thiès")
st.write("Vends tes produits, trouve des acheteurs !")
st.info("Pour publier : envoie 500 FCFA sur Wave / Orange Money au 766119037, puis remplis le formulaire.")

if "produits" not in st.session_state:
    st.session_state.produits = [
        {"nom": "Robe en wax", "prix": 8000, "vendeur": "Aminata", "whatsapp": "771234567", "categorie": "Habits", "photo": None, "paiement": "Wave"},
        {"nom": "Écouteurs Bluetooth", "prix": 5000, "vendeur": "Moussa", "categorie": "Accessoires", "whatsapp": "781234567", "photo": None, "paiement": "Cash à la livraison"},
    ]

st.subheader("Publier un produit")
with st.form("ajout"):
    nom = st.text_input("Nom du produit")
    prix = st.number_input("Prix en FCFA", min_value=0)
    vendeur = st.text_input("Ton nom")
    whatsapp = st.text_input("Ton numéro WhatsApp (ex: 771234567)")
    categorie = st.selectbox("Catégorie", ["Habits", "Téléphones", "Nourriture", "Beauté", "Autre"])
    paiement = st.selectbox("Comment l'acheteur peut te payer ?", ["Wave", "Orange Money", "Cash à la livraison"])
    photo = st.file_uploader("Photo du produit", type=["jpg", "png", "jpeg"])
    valider = st.form_submit_button("Publier - 500 FCFA")
    if valider and nom and prix:
        st.session_state.produits.append({"nom": nom, "prix": prix, "vendeur": vendeur, "whatsapp": whatsapp, "categorie": categorie, "photo": photo, "paiement": paiement})
        st.success("Produit publié ! N'oublie pas d'envoyer 500 FCFA au 766119037 sur Wave / Orange Money.")

st.subheader("Produits à vendre")
for p in st.session_state.produits:
    if p.get("photo"):
        st.image(p["photo"], width=250)
    st.write(f"**{p['nom']}** - {p['prix']} FCFA - {p['categorie']} - Vendeur: {p['vendeur']} - Paiement: {p.get('paiement', '')}")
    if p.get("whatsapp"):
        st.link_button("Contacter sur WhatsApp", f"https://wa.me/221{p['whatsapp']}")
    st.write("---")
