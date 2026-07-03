import streamlit as st
import pandas as pd

# ------------------------------
# Page Configuration
# ------------------------------

st.set_page_config(
    page_title="MoodBook",
    page_icon="📚",
    layout="wide"
)

# ------------------------------
# Load Data
# ------------------------------

books = pd.read_csv("books.csv")

# ------------------------------
# Header
# ------------------------------

st.title("📚 MoodBook")
st.subheader("Find the Perfect Book Based on Your Mood")

st.write("Select your current mood and discover books you'll enjoy.")

# ------------------------------
# Sidebar
# ------------------------------

st.sidebar.header("Choose Mood")

mood = st.sidebar.selectbox(
    "How are you feeling today?",
    sorted(books["Mood"].unique())
)

# ------------------------------
# Recommendation
# ------------------------------

recommended = books[books["Mood"] == mood]

st.markdown(f"## Books for **{mood}** Mood")

if len(recommended) > 0:

    for index, row in recommended.iterrows():

        with st.container():

            st.markdown("---")

            st.subheader(row["Title"])

            st.write(f"**Author:** {row['Author']}")

            st.write(f"**Genre:** {row['Genre']}")

            st.write(row["Description"])

else:

    st.warning("No books found.")

# ------------------------------
# Statistics
# ------------------------------

st.sidebar.markdown("---")

st.sidebar.write("### Dataset Statistics")

st.sidebar.write("Total Books:", len(books))

st.sidebar.write("Available Moods:", books["Mood"].nunique())

# ------------------------------
# Footer
# ------------------------------

st.markdown("---")

st.caption("Developed using Streamlit ❤️")