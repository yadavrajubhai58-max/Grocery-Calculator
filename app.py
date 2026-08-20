import streamlit as st

st.set_page_config(
    page_title="Grocery Bill Calculator",
    page_icon="🛒"
)

st.title("🛒 Grocery Bill Calculator")
st.write("Create your grocery bill easily!")


# Grocery items
items = [
    "Rice",
    "Wheat",
    "Milk",
    "Sugar",
    "Oil",
    "Vegetables",
    "Fruits",
    "Bread",
    "Eggs",
    "Other"
]

item = st.selectbox("Select Grocery Item", items)

col1, col2 = st.columns(2)

with col1:
    quantity = st.number_input(
        "Quantity",
        min_value=1,
        value=1
    )

with col2:
    price = st.number_input(
        "Price per item (₹)",
        min_value=0.0,
        value=0.0
    )

if "cart" not in st.session_state:
    st.session_state.cart = []

if st.button("➕ Add Item"):

    total = quantity * price

    st.session_state.cart.append({
        "Item": item,
        "Quantity": quantity,
        "Price": price,
        "Total": total
    })

    st.success(f"{item} added to cart!")

# Display cart
if st.session_state.cart:

    st.subheader("🧾 Grocery Bill")

    grand_total = 0

    for product in st.session_state.cart:

        st.write(
            f"**{product['Item']}** — "
            f"{product['Quantity']} × ₹{product['Price']:.2f} "
            f"= ₹{product['Total']:.2f}"
        )

        grand_total += product["Total"]

    st.divider()

    discount = st.number_input(
        "Discount (%)",
        min_value=0.0,
        max_value=100.0,
        value=0.0
    )

    discount_amount = grand_total * discount / 100
    final_amount = grand_total - discount_amount

    st.write(f"**Subtotal:** ₹{grand_total:.2f}")
    st.write(f"**Discount:** ₹{discount_amount:.2f}")

    st.success(
        f"### 💰 Final Amount: ₹{final_amount:.2f}"
    )

    if st.button("🗑️ Clear Bill"):
        st.session_state.cart = []
        st.rerun()