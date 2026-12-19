
import streamlit as st
import database
import pandas as pd

st.set_page_config(
    page_title="StockPilot",
    page_icon="📦",
    layout="wide"
)

st.title("📦 StockPilot")
st.subheader("Inventory Control Application")
st.write("Manage your products and monitor your inventory.")

menu = st.sidebar.selectbox(
    "Choose an option",
    [
        "Dashboard",
        "Add Product",
        "View Products",
        "Update Product",
        "Delete Product"
    ]
)

products = database.view_products()

if menu == "Dashboard":

    st.header("📊 Inventory Dashboard")

    if products:
        df = pd.DataFrame(
            products,
            columns=[
                "Product ID",
                "Product Name",
                "Category",
                "Quantity",
                "Price",
                "Low Stock Limit"
            ]
        )

        total_products = len(df)
        total_quantity = int(df["Quantity"].sum())
        total_value = (df["Quantity"] * df["Price"]).sum()
        low_stock_count = int(
            (df["Quantity"] <= df["Low Stock Limit"]).sum()
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Products", total_products)
        col2.metric("Total Stock", total_quantity)
        col3.metric("Inventory Value", f"₹{total_value:,.2f}")
        col4.metric("Low Stock Items", low_stock_count)

        st.divider()

        st.subheader("Recent Products")
        st.dataframe(
            df,
            hide_index=True,
            use_container_width=True
        )

        low_stock = df[
            df["Quantity"] <= df["Low Stock Limit"]
        ]

        if not low_stock.empty:
            st.warning("⚠️ Low Stock Alert!")

            for _, product in low_stock.iterrows():
                st.error(
                    f"{product['Product Name']} has only "
                    f"{product['Quantity']} items remaining!"
                )
        else:
            st.success("All products have sufficient stock!")

    else:
        st.info("No products available. Add products to get started.")


elif menu == "Add Product":

    st.header("➕ Add New Product")

    with st.form("add_product_form"):

        name = st.text_input("Product Name")
        category = st.text_input("Category")
        quantity = st.number_input(
            "Quantity", min_value=0, step=1
        )
        price = st.number_input(
            "Price", min_value=0.0, step=0.5
        )
        low_stock_limit = st.number_input(
            "Low Stock Limit", min_value=0, value=10, step=1
        )

        submit = st.form_submit_button("Add Product")

        if submit:

            if name.strip() and category.strip():

                database.add_product(
                    name.strip(),
                    category.strip(),
                    int(quantity),
                    price,
                    int(low_stock_limit)
                )

                st.success("Product added successfully!")
                st.rerun()

            else:
                st.warning("Please enter product name and category.")


elif menu == "View Products":

    st.header("📋 All Products")

    if products:

        df = pd.DataFrame(
            products,
            columns=[
                "Product ID",
                "Product Name",
                "Category",
                "Quantity",
                "Price",
                "Low Stock Limit"
            ]
        )

        low_stock = df[
            df["Quantity"] <= df["Low Stock Limit"]
        ]

        if not low_stock.empty:

            st.warning("⚠️ Low Stock Alert!")

            for _, product in low_stock.iterrows():

                st.error(
                    f"{product['Product Name']} has only "
                    f"{product['Quantity']} items remaining!"
                )

        else:
            st.success("All products have sufficient stock!")

        df["Price"] = df["Price"].apply(
            lambda x: f"₹{x:,.2f}"
        )

        st.dataframe(
            df,
            hide_index=True,
            use_container_width=True
        )

    else:
        st.info("No products available.")


elif menu == "Update Product":

    st.header("✏️ Update Product")

    if products:

        product_options = {
            f"{p[0]} - {p[1]}": p for p in products
        }

        selected_product = st.selectbox(
            "Select Product",
            list(product_options.keys())
        )

        product = product_options[selected_product]

        with st.form("update_product_form"):

            name = st.text_input(
                "Product Name",
                value=product[1]
            )

            category = st.text_input(
                "Category",
                value=product[2]
            )

            quantity = st.number_input(
                "Quantity",
                min_value=0,
                value=int(product[3]),
                step=1
            )

            price = st.number_input(
                "Price",
                min_value=0.0,
                value=float(product[4]),
                step=0.5
            )

            low_stock_limit = st.number_input(
                "Low Stock Limit",
                min_value=0,
                value=int(product[5]),
                step=1
            )

            submit = st.form_submit_button("Update Product")

            if submit:

                if name.strip() and category.strip():

                    updated = database.update_product(
                        product[0],
                        name.strip(),
                        category.strip(),
                        int(quantity),
                        price,
                        int(low_stock_limit)
                    )

                    if updated:
                        st.success("Product updated successfully!")
                        st.rerun()
                    else:
                        st.error("Product could not be updated.")

                else:
                    st.warning("Product name and category are required.")

    else:
        st.info("No products available to update.")


elif menu == "Delete Product":

    st.header("🗑️ Delete Product")

    if products:

        product_options = {
            f"{p[0]} - {p[1]}": p for p in products
        }

        selected_product = st.selectbox(
            "Select Product to Delete",
            list(product_options.keys())
        )

        product = product_options[selected_product]

        st.write(f"Product Name: {product[1]}")
        st.write(f"Category: {product[2]}")
        st.write(f"Quantity: {product[3]}")

        confirm = st.checkbox(
            "I confirm that I want to delete this product."
        )

        if st.button("Delete Product"):

            if confirm:

                deleted = database.delete_product(product[0])

                if deleted:
                    st.success("Product deleted successfully!")
                    st.rerun()
                else:
                    st.error("Product could not be deleted.")

            else:
                st.warning("Please confirm before deleting.")

    else:
        st.info("No products available to delete.")
