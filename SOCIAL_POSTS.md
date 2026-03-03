# Social Media Launch Posts

Here are tailored posts for Twitter and LinkedIn. They are written to sound like a serious builder sharing insights, not just "hyping" a product.

---

## 🐦 Twitter / X (Building in Public Style)

### Option 1: The "Problem & Solution" (Best for engagement)
**Hook:** Standard embedding models are bad at Marathlish. I fixed it.

Most AI models treat "Mala loan hava ahe" and "I want a loan" as completely different vectors.
For building apps in Maharashtra, this is a blocker.

So I spent the weekend fine-tuning `all-MiniLM-L6-v2` specifically for code-mixed Marathlish (Marathi-English).

**The Result:** `marathlish-minilm-v1`
• Size: ~80MB (Runs in browser/edge)
• Maps Marathlish queries directly to English semantic targets.
• "Net chalat nahi" → 0.5 Similarity → "Internet is not working"

It’s open-source on Hugging Face now.
Perfect for semantic search routers in Indian fintech/commerce apps.

Link in bio/reply. 
#AI #NLP #OpenSource #BuildInPublic #Marathlish

---

### Option 2: The "Technical Insight" (High signal)
I just published `marathlish-minilm-v1`.
It’s a sentence-transformer fine-tuned on synthetic Marathi instruction pairs.

**Why build this?**
RAG pipelines fail when standard users type Marathlish queries ("Bhau paise pathvayche").
Large LLMs are too slow/expensive for simple routing.
We needed a tiny embedding model just for this mapping.

**Stack:**
- Base: `sentence-transformers/all-MiniLM-L6-v2`
- Training: Contrastive Loss (MultipleNegativesRankingLoss)
- Data: Synthetic generation via diverse templates & manual noisy prompts.

It solves the "Intent Classification" problem for Marathlish without needing an LLM call.
Repo is live. 

---

### Option 3: Short & Punchy (For quick updates)
Ship day. 🚢

Built and open-sourced **Marathlish-MiniLM**.
A lightweight vector model that understands code-mixed Marathi/English.

Input: "Bhau paise pathvayche"
Match: "Money Transfer"
Score: High.

Runs locally. No API costs.
Grab it on Hugging Face: [Link]

#NLP #Marathlish #AI

---

## 💼 LinkedIn (Professional & Impact)

### Option 1: The "Builder" Narrative
**Subject: Solving the Semantic Search problem for Maharashtra.**

If you are building an AI application for regional Indian users, you hit a wall pretty quickly: **Language Switching.**
Users rarely type in pure English. They type in code-mixed languages (e.g., "Balance check karaycha ahe").

Standard open-source models (like BERT or MiniLM) are trained primarily on English data. They struggle to map these Marathlish queries to the correct technical intent.

To solve this for my own projects, I fine-tuned a custom sentence-transformer model: **Marathlish-MiniLM-v1.**

**What it does:**
It creates a shared vector space where a Marathlish query and its English equivalent sit essentially on top of each other.
- "Wifi band padla" maps to "Internet Issue".
- "Loan kase gheu?" maps to "Loan Application".

**Why it matters:**
It allows developers to build semantic search and chatbots that "just understand" local users, without needing massive LLMs or expensive API calls. It runs efficiently on the CPU.

I’ve open-sourced the model and the training code on Hugging Face and GitHub.
Give it a spin if you are building for Bharat. 🇮🇳

[Link to Hugging Face]

#ArtificialIntelligence #NLP #OpenSource #Marathlish #MachineLearning

---

### Option 2: The "Technical Deep Dive"
**Subject: Fine-tuning Embeddings for Code-Mixed Languages**

I spent some time experimenting with Contrastive Loss functions to improve semantic retrieval for Marathlish data.

The goal was simple: Create a lightweight (<100MB) model that can run intent classification on the edge, handling inputs like "Order kadhi yeil?".

I used `sentence-transformers` to fine-tune `all-MiniLM-L6-v2`. The key challenge was generating high-quality synthetic 5000+ pairs that captured the nuance of informal conversational Marathi versus formal English intents.

The final model, `marathlish-minilm-v1`, is now live.
It achieves strong cosine similarity scores on unseen test queries and generalizes well to domain-specific slang.

If you are working on RAG or Semantic Search for regional Indian languages, this might save you some time.

Check out the weights and code here:
[Link]

#DeepLearning #Transformers #Marathlish #DevCommunity
