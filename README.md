# 🧠 Emotion Journal Analyser

An AI-powered journaling app that analyses the emotional tone of written reflections using **Natural Language Processing (NLP)**.  
This project explores how **ethical AI** can support people struggling with **mental health**.

---

## 🌍 Overview

The **Emotion Journal Analyser** allows users to write daily journal entries and receive instant emotional feedback powered by a fine-tuned NLP model.  
It visualises emotional trends over time, helping users reflect on their wellbeing and track emotional progress.

Built with:
- 🧩 **Python** — core language  
- 🤗 **Transformers** — pre-trained NLP model for emotion detection  
- 🔥 **PyTorch** — deep learning backend for inference  
- 📊 **pandas + matplotlib** — data storage and emotion trend visualisation  
- ⚡ **Streamlit** — clean, interactive web app interface  

---

## 💡 Motivation

Rehabilitation and mental health support are crucial parts of reducing reoffending and helping people reintegrate into society.  
This project explores how AI can:
- Encourage **self-reflection** through emotional journaling  
- Provide insights into **emotional wellbeing** over time  
- Demonstrate the potential of **ethical AI** in the criminal justice system  

---

## 🧰 Tech Stack

| Library | Purpose |
|----------|----------|
| **Transformers** | Load and use pre-trained NLP models (e.g. DistilRoBERTa) for emotion classification |
| **PyTorch** | Backend deep learning framework powering Transformers |
| **Streamlit** | Build an interactive web app interface for emotion analysis |
| **pandas** | Store and manage journal entries and their predicted emotions |
| **matplotlib** | Visualise emotional trends and most frequent emotions |

---

## 🚀 Features

✅ **Emotion Detection:**  
Analyses each journal entry to classify emotions like *joy, sadness, anger, fear, surprise,* and *neutrality.*

✅ **Trend Visualisation:**  
Plots how emotions evolve across multiple entries using bar and line charts.

✅ **Real-time Feedback:**  
Instantly displays top emotion and model confidence.

✅ **Interactive UI:**  
Streamlit-powered interface for simplicity and accessibility.

✅ **Ethical Focus:**  
Demonstrates AI’s potential in improving rehabilitation and mental health outcomes.

---

## 🧩 How It Works

1. User writes a journal entry in the Streamlit app.  
2. The text is analysed using a **Hugging Face emotion model** (`j-hartmann/emotion-english-distilroberta-base`).  
3. The app returns emotion probabilities, displays a **bar chart**, and saves the top emotion.  
4. Users can see their **emotional patterns over time** visualised with matplotlib.  

---

## 🖥️ Installation

Clone the repository:
```bash
git clone https://github.com/yourusername/emotion-journal-analyzer.git
cd emotion-journal-analyzer

Install dependencies:
pip install -r requirements.txt

Run the app:
streamlit run emotion_app.py
```
---

**Visual Output:**
- Bar chart of all emotions detected  
- Trend graph showing most frequent emotions over sessions  

---

## 🌱 Future Improvements

- Add **date tracking** to visualise emotion changes by day/week  
- Include **sentiment (positive/negative)** comparison  
- Store entries securely in a **local or cloud database**  
- Integrate **text summarisation** for daily mood summaries  
- Add **multilingual support** for broader accessibility  

---

## 🎯 Key Learning Outcomes

- Practical experience with **Hugging Face Transformers**  
- Applied **PyTorch** for real-world NLP inference  
- Built a functional **AI web app** using Streamlit  
- Designed an application that aligns with **ethical AI** and **social good** principles  

---

## 🤖 Model Used

[`j-hartmann/emotion-english-distilroberta-base`](https://huggingface.co/j-hartmann/emotion-english-distilroberta-base)  
Fine-tuned version of **DistilRoBERTa** for English emotion classification.

