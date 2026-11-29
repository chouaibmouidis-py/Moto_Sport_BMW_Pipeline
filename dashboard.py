"""Display only the source-permission review notice; no sports-data access."""

import streamlit as st


def main():
    st.set_page_config(
        page_title="BMW Motorsport — IMSA",
        layout="wide",
    )
    st.title("BMW Motorsport - IMSA")
    st.info(
        "Sports data display is temporarily suspended while source-use "
        "permissions are clarified."
    )


if __name__ == "__main__":
    main()
