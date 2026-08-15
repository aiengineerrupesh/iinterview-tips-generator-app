import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

# ---------- Page Config ----------
st.set_page_config(
    page_title="Interview Tips Generator",
    page_icon="🎯",
    layout="centered"
)

# ---------- Prompt Template ----------
prompt = PromptTemplate.from_template(
    """
    You are an expert career coach. Provide tailored, practical interview tips
    for the position of {position} at {company}.

    Highlight how the candidate can leverage their strengths in: {strengths}.
    Also help them prepare thoughtful answers for questions about their
    weaknesses, such as: {weaknesses}.

    Structure your response with clear headings and bullet points, covering:
    1. Understanding the role
    2. How to present the mentioned strengths effectively
    3. How to address the mentioned weaknesses honestly and positively
    4. Common interview questions to expect
    5. Final tips for the day of the interview
    """
)

# ---------- UI ----------
st.title("🎯 Interview Tips Generator")
st.caption("Get personalized, AI-generated interview preparation tips in seconds.")

with st.form("interview_form"):
    col1, col2 = st.columns(2)
    with col1:
        company = st.text_input("Company name", placeholder="e.g. Amazon")
    with col2:
        position = st.text_input("Position title", placeholder="e.g. AI Engineer")

    strength = st.text_input("Your strengths", placeholder="e.g. Generative AI, Python")
    weaknesses = st.text_input("Your weaknesses", placeholder="e.g. Public speaking")

    clicked = st.form_submit_button("Generate Tips", use_container_width=True)

# ---------- Logic ----------
if clicked:
    if not (company and position and strength and weaknesses):
        st.warning("⚠️ All fields are required.")
    elif not os.getenv("OPENAI_API_KEY"):
        st.error("❌ OPENAI_API_KEY not found. Please set it in your .env file.")
    else:
        try:
            with st.spinner("Generating your interview tips..."):
                llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
                formatted_prompt = prompt.format(
                    company=company,
                    position=position,
                    strengths=strength,
                    weaknesses=weaknesses,
                )
                response = llm.invoke(formatted_prompt)
                st.success("✅ Here are your tailored interview tips:")
                st.markdown(response.content)
        except Exception as e:
            st.error(f"Something went wrong while generating tips: {e}")
