import streamlit as st

st.title("Ma Boutique Thiès")
st.write("Vends tes produits, trouve des acheteurs !")

WAVE_LINK = "https://pay.wave.com/m/M_sn_iB2xTltaBAUn/c/sn/?amount=500"

if "produits" not in st.session_state:
    st.session_state.produits = [
        {"nom": "Robe en wax", "prix": 8000, "vendeur": "Aminata", "whatsapp": "771234567", "categorie": "Habits", "photo": None, "paiement": "Wave"},
        {"nom": "Écouteurs Bluetooth", "prix": 5000, "vendeur": "Moussa", "categorie": "Accessoires", "whatsapp": "781234567", "photo": None, "paiement": "Cash à la livraison"},
    ]
if "a_publier" not in st.session_state:
    st.session_state.a_publier = None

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
        st.session_state.a_publier = {"nom": nom, "prix": prix, "vendeur": vendeur, "whatsapp": whatsapp, "categorie": categorie, "photo": photo, "paiement": paiement}
        st.rerun()

if st.session_state.a_publier:
    st.warning("Pour publier, paie 500 FCFA. Choisis :")
    choix = st.radio("Payer avec :", ["Wave", "Orange Money"])
    if choix == "Wave":
        st.link_button("Payer 500F avec Wave - Fatoushop", WAVE_LINK)
    else:
        st.write("Envoie 500 FCFA au 766119037 sur Orange Money")
        st.link_button("Ouvrir Orange Money", "https://www.orange.sn/")
    if st.button("J'ai payé, publier mon produit"):
        st.session_state.produits.append(st.session_state.a_publier)
        st.session_state.a_publier = None
        st.success("Produit publié !")
        st.rerun()

st.subheader("Produits à vendre")
for p in st.session_state.produits:
    if p.get("photo"):
        st.image(p["photo"], width=250)
    st.write(f"**{p['nom']}** - {p['prix']} FCFA - {p['categorie']} - Vendeur: {p['vendeur']} - Paiement: {p.get('paiement', '')}")
    if p.get("whatsapp"):
        st.link_button("Contacter sur WhatsApp", f"https://wa.me/221{p['whatsapp']}")
    st.write("---")
