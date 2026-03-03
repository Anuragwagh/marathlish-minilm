import streamlit as st
from sentence_transformers import SentenceTransformer, util
import time

# Page Config
st.set_page_config(
    page_title="Marathlish Semantic Search",
    page_icon="🤖",
    layout="centered"
)

# Title & Description
st.title("🤖 Marathlish Semantic Search")
st.markdown("""
This demo uses the **Marathlish-MiniLM-v1** model to understand code-mixed Marathi-English queries.
Type a sentence in Marathlish (e.g., *'Paise pathvayche ahet'*) and it will find the closest English match.
""")

# Load Model (Cached to only load once)
@st.cache_resource
def load_model():
    # Load from the local path or from Hugging Face based on availability
    try:
        # Try loading from local path first (for development)
        return SentenceTransformer('../output/marathlish-model-v1')
    except:
        # Fallback to Hugging Face Hub (for deployment)
        return SentenceTransformer('anuragwagh0/marathlish-minilm-v1') 

model = load_model()

# Sidebar: Manage the Database
st.sidebar.header("📚 Semantic Database")
st.sidebar.markdown("The model searches through this list of English intents.")

default_intents = [
    "I want to apply for a personal loan",
    "I want to transfer money",
    "Internet is not working",
    "Check my account balance",
    "Contact customer support",
    "What is the interest rate?",
    "How to open a new bank account",
    "I want to return my order",
    "What are you doing?",
    "Talk to me",
    "How are you?"
]

# Allow user to add custom intents
custom_intents = st.sidebar.text_area("Add your own intents (one per line):", 
                                      value="\n".join(default_intents), 
                                      height=300)

intents = [line.strip() for line in custom_intents.split('\n') if line.strip()]

# Main Interface
query = st.text_input("💬 Enter Marathlish Query:", placeholder="e.g. Net chalat nahiye")

if st.button("Search Meaning") or query:
    if not query:
        st.warning("Please enter a query first.")
    else:
        with st.spinner('Computing vectors...'):
            start_time = time.time()
            
            # 1. Encode Database
            intent_embeddings = model.encode(intents)
            
            # 2. Encode User Query
            query_embedding = model.encode(query)
            
            # 3. Calculate Similarity
            scores = util.cos_sim(query_embedding, intent_embeddings)[0]
            
            # 4. Sort Results
            results = []
            for i in range(len(scores)):
                results.append((scores[i].item(), intents[i]))
            
            results.sort(key=lambda x: x[0], reverse=True)
            end_time = time.time()
            
        # Display Results
        st.success(f"Found matches in {end_time - start_time:.3f} seconds!")
        
        # Top Match Highlight
        top_score, top_text = results[0]
        st.markdown(f"### 🎯 Top Match: **{top_text}**")
        st.progress(max(0.0, min(1.0, top_score)))
        st.caption(f"Confidence Score: {top_score:.4f}")
        
        st.markdown("---")
        st.subheader("All Matches Ranked:")
        
        for score, text in results[1:6]: # Show top 5 others
            col1, col2 = st.columns([1, 4])
            with col1:
                st.write(f"**{score:.3f}**")
            with col2:
                st.write(text)
                st.progress(max(0.0, min(1.0, score)))

st.markdown("---")
st.markdown("Developed by **Anurag Wagh** | Powered by [Marathlish-MiniLM-v1](https://huggingface.co/anuragwagh0/marathlish-minilm-v1)")
