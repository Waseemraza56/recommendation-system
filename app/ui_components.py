"""Reusable pieces of the page."""

import pandas as pd
import streamlit as st

CARDS_PER_ROW = 5


def show_card(item):
    """Show one movie or book."""
    with st.container(border=True):
        if item.get("image_url"):
            st.image(item["image_url"], width="stretch")

        st.markdown(f"**{item['title']}**")
        if pd.notna(item["year"]):
            st.caption(str(item["year"]))

        people = item.get("authors", item.get("directors", []))
        st.caption(", ".join(people))
        st.caption(", ".join(item["genres"][:3]))

        if item.get("overview"):
            with st.expander("Story"):
                st.write(item["overview"])


def show_cards(results):
    """Show a table of items as rows of cards."""
    for start in range(0, len(results), CARDS_PER_ROW):
        row = results.iloc[start:start + CARDS_PER_ROW]
        columns = st.columns(CARDS_PER_ROW)
        for column, (_, item) in zip(columns, row.iterrows()):
            with column:
                show_card(item)