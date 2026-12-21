# 🔐 CryptX

### Cryptographic Hashing, Message Authentication, and Replay Attack Defense Demonstration System

## About the Project

Hi! This is **CryptX**, my individual final project for the Cryptography course.

I developed this project using Python and Streamlit to explore and demonstrate some important concepts in cryptography. Instead of only learning the theories, I wanted to build something practical that allows users to try different cryptographic techniques and see how they work.

CryptX currently has three main modules:

## ✨ Features

### 1. SHA-256 Hash Analyzer
This module allows users to enter a text message and generate its SHA-256 hash.

- Generate SHA-256 hashes.
- Compare two messages and their hashes.
- See how changing even a small part of a message produces a different hash.

### 2. HMAC Authentication
This module demonstrates how HMAC can be used to verify message authenticity and integrity with a shared secret key.

- Generate HMAC-SHA256.
- Verify a message using its secret key.
- Test what happens when the message or key is changed.

### 3. Replay Attack & Defense Simulator
This is one of the main parts of my project. It demonstrates how a replay attack works and how nonce-based protection can help prevent it.

- Generate requests containing a message, nonce, and HMAC.
- Test a vulnerable server that accepts repeated requests.
- Test a protected server that rejects requests with reused nonces.
- Compare the results of both scenarios.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Building the web interface |
| hashlib | SHA-256 hashing |
| hmac | Message authentication |
| secrets | Generating random nonces |

## 📂 Project Structure

```text
CryptX/
│
├── app.py
├── requirements.txt
├── README.md
│
└── modules/
    ├── __init__.py
    ├── hash_tools.py
    ├── hmac_tools.py
    └── replay_lab.py
```

## 🚀 How to Run the Project

If you want to try CryptX on your computer, follow these steps.

**Step 1: Clone this repository**

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

**Step 2: Open the project folder**

```bash
cd CryptX
```

**Step 3: Install the required package**

```bash
pip install -r requirements.txt
```

**Step 4: Run the application**

```bash
streamlit run app.py
```

After running the command, Streamlit will provide a local URL where you can open the application in your browser.

## 🧪 What I Tested

During development, I tested the main functions of each module.

| Module | What I Tested |
|---|---|
| SHA-256 | Same messages, different messages, and hash comparison |
| HMAC | Correct key, incorrect key, and modified messages |
| Replay Attack | Reusing the same request on vulnerable and protected servers |

## ⚠️ Limitations

This project is mainly for educational purposes, so it is not designed for real-world production use.

Some limitations include:

- It does not provide message encryption or confidentiality.
- HMAC requires both parties to keep the shared secret key secure.
- Used nonces are stored temporarily in memory.
- Nonce records are lost when the application restarts.

## 🎯 What I Learned

Through this project, I gained practical experience with:

- Understanding how SHA-256 hashing works.
- Implementing HMAC authentication using Python.
- Understanding replay attacks and nonce-based protection.
- Building a simple web application with Streamlit.
- Testing different security scenarios.

## 👨‍💻 Developer

**KAEU Topin**

Individual Final Project – Cryptography Course  
Cambodia Academy of Digital Technology (CADT)

---

*Built with Python, curiosity, and a lot of debugging. 😅*