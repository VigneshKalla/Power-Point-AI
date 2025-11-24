Here is your **clean, professional, full GitHub-ready README.md**, written based entirely on your **frontend (Streamlit UI), backend (python-pptx generator), and n8n workflow** that you shared.

---

# 📊 PowerPoint AI — Prompt-to-Presentation Generator

A fully automated system that converts **any text prompt** into a complete, professionally designed **PowerPoint presentation (.pptx)** using:

* 🚀 **Streamlit Frontend**
* 🤖 **Python-pptx Backend Generator**
* 🔗 **n8n Workflow Automation**
* 🧠 **Gemini Content LLM (PaLM / Gemini 1.5)**

This repository contains the entire workflow that allows a user to type a topic → the system generates Python code → executes it → returns a styled PowerPoint file.

---

## ⭐ Project Overview

PowerPoint AI enables users to:

1. Enter a **presentation topic** in a beautiful UI input bar.
2. Send the topic through an **n8n webhook**.
3. Generate **Python-pptx code** using Google Gemini.
4. Execute the code automatically to create the `.pptx` file.
5. Provide a **download button** for instant access to the presentation.

Everything is fully automated—no manual editing required.

---

## 🏗️ Architecture Diagram

```
User Prompt (Streamlit UI)
        ↓
Webhook → n8n Workflow
        ↓
Gemini Model generates python-pptx code
        ↓
Code returned to Streamlit → app2.py
        ↓
Python executes → creates powerpointai_ppt.pptx
        ↓
User downloads the final PPT
```

---

## 🔧 Tech Stack

| Component     | Technology                                    |
| ------------- | --------------------------------------------- |
| Frontend      | Streamlit (Custom UI, chat-style input)       |
| Backend       | python-pptx                                   |
| Automation    | n8n Workflow                                  |
| LLM           | Google Gemini Content Model                   |
| File Handling | Subprocess execution of generated Python code |

---

## 🖥️ Frontend (Streamlit App)

The Streamlit UI includes:

* Centered **PowerPoint AI** headline
* Modern rounded **chat-style input bar**
* Automatic “Generate PPT” trigger
* Center-aligned **Download Presentation** button
* Footer with branding

➡️ Full code available in **`app.py`** 

### Key Features

✔ Clean minimal UI
✔ Centered chat-input prompt
✔ Auto trigger on text submission
✔ Custom CSS for modern look & feel
✔ Download button only appears after file exists

---

## 🔁 Backend (Dynamic PPT Code Generator)

The system does **not** use static templates.
Instead, the LLM **writes Python-pptx code dynamically** based on your topic.

* n8n returns code as a string
* Streamlit writes it into **`app2.py`**
* The code runs and generates **`powerpointai_ppt.pptx`**

➡️ Example generated file: **/mnt/data/powerpointai_ppt.pptx**
➡️ Python-pptx example code: **`app2.py`** 

### Formatting Rules Used

* Times New Roman for all text
* Centered titles (Blue RGB(0, 51, 153))
* Justified bullets
* Light-Gray background
* Structured hierarchy: Title → Content → Visual ops
* Special centered slides:

  * Topic Slide
  * Any Questions
  * Thank You

---

## 🔗 n8n Workflow (Prompt-to-Presentation Generator)

The n8n workflow includes:

### **1. Receive PPT Request (Webhook)**

Accepts JSON:

```json
{ "prompt": "Your PPT topic" }
```

### **2. PPT Outline & Code Generator**

Uses Gemini Content Model to generate full python-pptx code with strict formatting rules.

### **3. Return Automation Script**

Responds with the generated Python code which Streamlit runs locally.

➡️ Complete workflow JSON: **Prompt-to-Presentation Generator.json**


---

## 📂 File Structure

```
📦 PowerPoint AI
 ┣ 📜 app.py                 → Streamlit frontend
 ┣ 📜 app2.py                → Auto-generated python-pptx backend
 ┣ 📜 Prompt-to-Presentation Generator.json  → n8n workflow
 ┣ 📜 Promote.txt            → Prompt rules for Gemini
 ┣ 📁 Files Folder/
 ┃ ┗ powerpointai_ppt.pptx   → Generated PPT output
 ┗ README.md                 → (you are here)
```

---

## 🚀 How to Run Locally

### 1️⃣ Install dependencies

```bash
pip install streamlit python-pptx requests
```

### 2️⃣ Start the Streamlit UI

```bash
streamlit run app.py
```

### 3️⃣ In the UI

* Type your topic
* Wait for code generation
* Download your `.pptx`

---

## 🧠 How Gemini Generates Slides

The LLM follows a strict prompt (stored in **Promote.txt** ):

* Creates topic slide
* Multi-level bullets
* Optional emojis (professional only)
* Visual placeholders
* Special centered slide formatting
* Fully justified body text
* Consistent theme across all slides

It expands short content into detailed structured slides.

---

## 📝 Example Content Used During Testing

Your test content (Agentic AI, Generative AI, Prompt Engineering, etc.)
is stored in **file4** 

---

## 🎯 Features & Benefits

### ⭐ For Users

* Zero design effort
* Instant professional PPT
* Clean formatting
* Fully automated workflow

### ⭐ For Developers

* Dynamic PPT generation
* Modular codebase
* Extendable themes
* Works with any LLM

---

## 📌 Future Enhancements

* Multiple design themes
* Slide preview inside Streamlit
* Image generation using Gemini Vision
* Chart auto-generation
* Multi-language PPT support
* User account history

---

## 💙 Credits

Built by **Vignesh Kalla**, powered by:

* Streamlit
* python-pptx
* n8n
* Google Gemini


