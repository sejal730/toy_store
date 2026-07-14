import streamlit as st
import pandas as pd
from PIL import Image
from main import recommend_toys

# ---------------- PAGE SETUP ----------------
st.set_page_config(
    page_title="Toy Store",
    page_icon="🧸",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
df = pd.read_csv("toy_dataset.csv")

# ---------------- SESSION STATE ----------------
if "cart" not in st.session_state:
    st.session_state.cart = []

if "wishlist" not in st.session_state:
    st.session_state.wishlist = []

# ---------------- SIDEBAR ----------------
st.sidebar.title("🧸 Toy Store")
try:
    st.sidebar.image("images/teddy.jpg", width=180)
except Exception:
    pass

st.sidebar.success("🎉 Flat 20% OFF")
st.sidebar.write(f"🛒 Cart Items: {len(st.session_state.cart)}")
st.sidebar.write(f"❤️ Wishlist Items: {len(st.session_state.wishlist)}")
st.sidebar.write("Welcome to our Toy Store!")

# ---------------- TITLE ----------------
st.title("🧸 Toy Store")
st.subheader("Welcome to our Simple Toy Store")
st.info("🔥 Buy 2 Toys and Get 10% OFF")

# ---------------- SEARCH ----------------
search = st.text_input("🔍 Search Toy")

# ---------------- CATEGORY ----------------
category = st.selectbox(
    "📂 Select Category",
    ["All"] + list(df["Category"].unique())
)

# ---------------- PRICE ----------------
price = st.slider(
    "💰 Maximum Price",
    100,
    3000,
    3000
)

# ---------------- FILTER ----------------
filtered = df.copy()

if search:
    filtered = filtered[
        filtered["ToyName"].str.contains(search, case=False, na=False)
    ]

if category != "All":
    filtered = filtered[
        filtered["Category"] == category
    ]

filtered = filtered[
    filtered["Price"] <= price
]

# ---------------- DASHBOARD ----------------
st.markdown("---")

c1, c2, c3 = st.columns(3)

c1.metric("🧸 Total Toys", len(df))
c2.metric("📂 Categories", df["Category"].nunique())
c3.metric("⭐ Avg Rating", round(df["Rating"].mean(), 1))

st.markdown("---")

# ---------------- TOP TOYS ----------------
st.header("🔥 Top Rated Toys")

top = df.sort_values("Rating", ascending=False).head(5)

st.dataframe(
    top[["ToyName", "Category", "Price", "Rating"]]
)

st.markdown("---")

# ---------------- PRODUCTS ----------------
st.header("🛍️ Available Toys")

for i, row in filtered.iterrows():

    col1, col2 = st.columns([1, 2])

    with col1:
        try:
            img = Image.open("images/" + row["Image"])
            st.image(img, width=180)
        except Exception:
            st.write("No Image")

    with col2:
        st.subheader(row["ToyName"])
        st.write("🏷️ Category :", row["Category"])
        st.write("💰 Price : ₹", row["Price"])
        st.write("⭐ Rating :", row["Rating"])
        st.write("👶 Age :", row["AgeGroup"])

        btn_col1, btn_col2, btn_col3 = st.columns(3)

        with btn_col1:
            if st.button("🛒 Add to Cart", key="cart" + str(i)):
                st.session_state.cart.append(row.to_dict())
                st.success(f"{row['ToyName']} added to cart!")

        with btn_col2:
            if st.button("💳 Buy Now", key="buy" + str(i)):
                st.balloons()
                st.success("🎉 Order Placed Successfully!")

        with btn_col3:
            if st.button("❤️ Wishlist", key="wish" + str(i)):
                st.session_state.wishlist.append(row.to_dict())
                st.success(f"{row['ToyName']} added to wishlist!")

    st.markdown("---")

# ---------------- RECOMMENDATION ENGINE ----------------
st.header("🤖 Recommendation Engine")

toy = st.selectbox(
    "Select a Toy",
    df["ToyName"]
)

if st.button("Recommend Toys"):

    result = recommend_toys(toy)

    if result.empty:
        st.warning("No Recommendation Found")
    else:
        st.success("Recommended Toys")

        for i, row in result.iterrows():

            col1, col2 = st.columns([1, 2])

            with col1:
                try:
                    img = Image.open("images/" + row["Image"])
                    st.image(img, width=150)
                except Exception:
                    st.write("No Image")

            with col2:
                st.subheader(row["ToyName"])
                st.write("🏷️ Category :", row["Category"])
                st.write("💰 Price : ₹", row["Price"])
                st.write("⭐ Rating :", row["Rating"])
                st.write("👶 Age :", row["AgeGroup"])

                rec_col1, rec_col2 = st.columns(2)

                with rec_col1:
                    if st.button("🛒 Add to Cart", key="rec_cart" + str(i)):
                        st.session_state.cart.append(row.to_dict())
                        st.success(f"{row['ToyName']} Added to Cart!")

                with rec_col2:
                    if st.button("💳 Buy Now", key="rec_buy" + str(i)):
                        st.balloons()
                        st.success("🎉 Order Placed Successfully!")

            st.markdown("---")

# ---------------- CUSTOMER REVIEWS ----------------
st.header("⭐ Customer Reviews")

st.success("⭐⭐⭐⭐⭐ Teddy Bear is very soft and kids love it!")
st.success("⭐⭐⭐⭐ Remote Car is fast and easy to use!")
st.success("⭐⭐⭐⭐⭐ Robot Toy is the favourite toy for children!")

# ---------------- CONTACT ----------------
st.header("📞 Contact Us")

st.write("📧 Email : toystore@gmail.com")
st.write("📱 Phone : +91 9876543210")
st.write("📍 Address : Nashik, Maharashtra")

# ---------------- ABOUT ----------------
st.header("ℹ️ About")

st.write("""
This Toy Store is a Simple E-commerce Website
developed using:

✅ Python

✅ Streamlit

✅ Pandas

✅ Scikit-learn

It also includes a Machine Learning Recommendation Engine
to recommend similar toys.
""")

# ---------------- CART ----------------
st.header("🛒 Shopping Cart")

if len(st.session_state.cart) == 0:
    st.info("Your cart is empty.")
else:
    for item in st.session_state.cart:
        st.write("✅", item["ToyName"])

# ---------------- WISHLIST ----------------
st.header("❤️ My Wishlist")

if len(st.session_state.wishlist) == 0:
    st.info("Wishlist is Empty")
else:
    for item in st.session_state.wishlist:
        st.write("❤️", item["ToyName"])

# ---------------- FOOTER ----------------
st.markdown("---")

st.markdown(
    "<h3 style='text-align:center;'>❤️ Developed by Sejal Pawar ❤️</h3>",
    unsafe_allow_html=True
)