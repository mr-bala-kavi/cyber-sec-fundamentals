# -*- coding: utf-8 -*-
"""
Generator for: Cyber_Security_Fundamentals_for_Beginners.ipynb
A beginner-friendly (even for non-IT people) guide to entering cyber security.
Run:  python build_notebook.py
"""
import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

def md(text):
    cells.append(nbf.v4.new_markdown_cell(text))

def code(text):
    cells.append(nbf.v4.new_code_cell(text))

# ----------------------------------------------------------------------
# TITLE
# ----------------------------------------------------------------------
md(r"""
# 🛡️ Cyber Security Fundamentals — A Beginner's Field Guide

### *Everything a newcomer needs to learn before stepping into cyber security*

---

**Who is this for?**
- People with **zero IT background** who are curious about cyber security
- Students, career-switchers, and beginners who want a clear roadmap
- Anyone who wants to understand "how to keep computers and data safe"

**How to read this document**
- Every concept is explained in **plain English first**, then with a simple diagram.
- 📊 The grey code blocks draw diagrams — just press **▶ Run** (or `Shift + Enter`) on each one.
- 🧠 Look for the **"In simple words"** boxes — those explain ideas like you're explaining to a friend.

> 💡 **Think of cyber security like protecting a house.** You have doors (entry points),
> locks (passwords), an alarm system (monitoring), and rules about who gets a key (access control).
> Everything below builds on this one simple idea.

---
""")

# ----------------------------------------------------------------------
# SETUP CELL
# ----------------------------------------------------------------------
md(r"""
## ⚙️ One-time setup (run this first)

This installs/loads the drawing tools used for the diagrams. Just run it once.
""")

code(r"""# If matplotlib is not installed, uncomment the next line:
# !pip install matplotlib

%matplotlib inline
import warnings
warnings.filterwarnings("ignore")          # keep the output clean
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Wedge
import numpy as np

plt.rcParams['figure.dpi'] = 110
plt.rcParams['font.size'] = 11
print("Tools loaded. You are ready. Run the diagram cells below.")
""")

# ----------------------------------------------------------------------
# TABLE OF CONTENTS
# ----------------------------------------------------------------------
md(r"""
## 🗂️ What you will learn (Table of Contents)

| # | Topic | In one line |
|---|-------|-------------|
| 1 | **What is Cyber Security?** | Why we protect computers and data |
| 2 | **The CIA Triad** | The 3 golden goals of all security |
| 3 | **Common Threats & Attacks** | The "bad guys" and their tricks |
| 4 | **Networking Basics** | How computers talk to each other |
| 5 | **Operating Systems & Linux** | The ground you must stand on |
| 6 | **Cryptography (Secret Codes)** | How data is locked and unlocked |
| 7 | **Authentication & Access Control** | Who are you & what can you touch |
| 8 | **Defense in Depth** | Layers of protection, like an onion |
| 9 | **Security Tools You Should Know** | The toolbox of a professional |
| 10 | **Cyber Hygiene (Daily Habits)** | Simple habits that stop 90% of attacks |
| 11 | **Domains & Career Paths** | Which job in cyber suits you |
| 12 | **A 6-Month Learning Roadmap** | Step-by-step study plan |
| 13 | **Certifications & Free Resources** | Where to learn and prove your skills |

---
""")

# ----------------------------------------------------------------------
# 1. WHAT IS CYBER SECURITY
# ----------------------------------------------------------------------
md(r"""
## 1️⃣ What is Cyber Security?

**Cyber security** is the practice of protecting **computers, networks, phones, and data**
from theft, damage, or unauthorized access.

> 🧠 **In simple words:** Just like a bank hires security guards, cameras, and vaults to protect money,
> organizations use cyber security to protect their **information** — customer details, passwords,
> money, photos, business secrets, and more.

**Why does it matter?**
- 💳 Your bank account, UPI, and credit cards live online.
- 🏥 Hospitals store your health records digitally.
- 🏢 Companies lose **millions** when hackers steal or lock their data.
- 📱 Your phone holds your photos, messages, and identity.

**Three types of "things" we protect:**

| What | Example | If lost... |
|------|---------|-----------|
| 🖥️ **Hardware** | Laptops, servers, phones | Stolen device = stolen data |
| 💾 **Software & Data** | Files, apps, databases | Leaked passwords, photos |
| 🌐 **Networks** | Wi-Fi, internet connections | Hackers sneak in remotely |

Run the cell below to see the **"What we protect"** map.
""")

code(r"""fig, ax = plt.subplots(figsize=(9, 5.5))
ax.set_xlim(0, 10); ax.set_ylim(0, 8); ax.axis('off')
ax.set_title("What Cyber Security Protects", fontsize=15, fontweight='bold', pad=12)

# central shield
center = FancyBboxPatch((4, 3.2), 2, 1.6, boxstyle="round,pad=0.1",
                        fc='#1f4e79', ec='black', lw=2)
ax.add_patch(center)
ax.text(5, 4.0, "CYBER\nSECURITY", ha='center', va='center',
        color='white', fontsize=12, fontweight='bold')

items = [
    ("Devices\n(laptops, phones)", 1.5, 6.5, '#2e75b6'),
    ("Data\n(files, passwords)", 8.5, 6.5, '#c55a11'),
    ("Networks\n(Wi-Fi, internet)", 1.5, 1.3, '#548235'),
    ("People\n(users, identity)", 8.5, 1.3, '#7030a0'),
]
for txt, x, y, c in items:
    box = FancyBboxPatch((x-1.3, y-0.6), 2.6, 1.2, boxstyle="round,pad=0.08",
                         fc=c, ec='black', lw=1.5)
    ax.add_patch(box)
    ax.text(x, y, txt, ha='center', va='center', color='white',
            fontsize=10, fontweight='bold')
    arrow = FancyArrowPatch((x, y), (5, 4), arrowstyle='-|>',
                            mutation_scale=18, color='grey', lw=1.5,
                            connectionstyle="arc3,rad=0.0")
    ax.add_patch(arrow)

plt.tight_layout(); plt.show()
""")

# ----------------------------------------------------------------------
# 2. CIA TRIAD
# ----------------------------------------------------------------------
md(r"""
## 2️⃣ The CIA Triad — The 3 Golden Goals

Every single thing in cyber security exists to protect **three** goals.
We call them the **CIA Triad** (nothing to do with the spy agency!).

| Letter | Goal | Means | Real-life example |
|--------|------|-------|-------------------|
| **C** | **Confidentiality** | Only the right people can see the data | Your bank PIN is secret |
| **I** | **Integrity** | Data is not secretly changed | Nobody edits your exam marks |
| **A** | **Availability** | Data/service is there when you need it | ATM works when you need cash |

> 🧠 **In simple words:**
> - **Confidentiality** = *Keep secrets secret.*
> - **Integrity** = *Keep things accurate & untampered.*
> - **Availability** = *Keep things working & reachable.*

If a hacker breaks **any one** of these, that's a security incident.
Run the cell to see the famous **CIA Triangle**.
""")

code(r"""fig, ax = plt.subplots(figsize=(8, 7))
ax.set_xlim(0, 10); ax.set_ylim(0, 9); ax.axis('off')
ax.set_title("The CIA Triad — Foundation of Security", fontsize=15, fontweight='bold')

# triangle corners
pts = np.array([[5, 8], [1.5, 1.5], [8.5, 1.5]])
tri = plt.Polygon(pts, closed=True, fc='#eaf1fb', ec='#1f4e79', lw=2.5)
ax.add_patch(tri)

labels = [
    ("CONFIDENTIALITY", "Keep secrets secret", 5, 8.4, '#c00000'),
    ("INTEGRITY", "Keep data accurate", 0.9, 0.9, '#548235'),
    ("AVAILABILITY", "Keep it working", 9.1, 0.9, '#2e75b6'),
]
for title, sub, x, y, c in labels:
    ha = 'center' if x == 5 else ('left' if x < 5 else 'right')
    ax.text(x, y, title, ha=ha, va='center', fontsize=12, fontweight='bold', color=c)
    ax.text(x, y-0.45 if x==5 else y-0.45, sub, ha=ha, va='center',
            fontsize=9.5, color='#444', style='italic')

ax.text(5, 3.4, "SECURE\nDATA", ha='center', va='center',
        fontsize=13, fontweight='bold', color='#1f4e79')
plt.tight_layout(); plt.show()
""")

# ----------------------------------------------------------------------
# 3. THREATS & ATTACKS
# ----------------------------------------------------------------------
md(r"""
## 3️⃣ Common Threats & Attacks (Know Your Enemy)

You can't defend against what you don't understand. Here are the most common attacks —
explained with everyday comparisons.

| Attack | What it is | Everyday comparison |
|--------|-----------|---------------------|
| 🎣 **Phishing** | Fake emails/SMS that trick you into giving passwords | A stranger in a fake uniform asking for your house keys |
| 🦠 **Malware** | Harmful software (viruses, worms) | A disease that infects your computer |
| 🔒 **Ransomware** | Locks your files & demands money | A burglar changing your locks and selling you the new key |
| 🕵️ **Social Engineering** | Manipulating *people*, not computers | A con-artist sweet-talking a guard |
| 💪 **Brute Force** | Trying millions of passwords until one works | A thief trying every key on a giant keyring |
| 🌊 **DDoS** | Flooding a website so it crashes | 10,000 fake customers blocking a shop's door |
| 🐛 **Zero-Day** | Attack using an unknown, unpatched flaw | A secret tunnel nobody knew existed |
| 🎭 **Man-in-the-Middle** | Secretly listening between two people | Someone reading your letters before delivering them |

> ⚠️ **Most important truth in cyber security:**
> **90%+ of attacks start with a human mistake** (clicking a bad link, weak password, reused password).
> *Technology is hard to hack — people are easy to trick.*

Run the cell to see how a typical **phishing attack** unfolds, step by step.
""")

code(r"""fig, ax = plt.subplots(figsize=(11, 3.5))
ax.set_xlim(0, 11); ax.set_ylim(0, 3); ax.axis('off')
ax.set_title("Anatomy of a Phishing Attack (the most common attack)",
             fontsize=14, fontweight='bold', pad=10)

steps = [
    ("1. BAIT\nHacker sends\nfake email", '#c55a11'),
    ("2. HOOK\nYou click the\nlink", '#e8a33d'),
    ("3. TRAP\nFake login\npage appears", '#bf9000'),
    ("4. CATCH\nYou type your\npassword", '#a61c1c'),
    ("5. LOSS\nHacker steals\nyour account", '#7b0000'),
]
x = 0.4
for i, (txt, c) in enumerate(steps):
    box = FancyBboxPatch((x, 0.8), 1.7, 1.4, boxstyle="round,pad=0.08",
                         fc=c, ec='black', lw=1.3)
    ax.add_patch(box)
    ax.text(x+0.85, 1.5, txt, ha='center', va='center', color='white',
            fontsize=9.5, fontweight='bold')
    if i < len(steps)-1:
        ax.add_patch(FancyArrowPatch((x+1.75, 1.5), (x+2.05, 1.5),
                     arrowstyle='-|>', mutation_scale=20, color='black', lw=2))
    x += 2.1

plt.tight_layout(); plt.show()
""")

# ----------------------------------------------------------------------
# 4. NETWORKING BASICS
# ----------------------------------------------------------------------
md(r"""
## 4️⃣ Networking Basics — How Computers Talk

To protect networks, you must first understand how data **travels**.

> 🧠 **In simple words:** The internet is like a **postal system**.
> Your data is broken into **letters (packets)**, each has a **to/from address (IP address)**,
> and travels through **post offices (routers)** until it reaches the destination.

**Must-know terms (learn these by heart):**

| Term | What it means | Simple comparison |
|------|---------------|-------------------|
| **IP Address** | A device's unique address | Your home address |
| **MAC Address** | A device's permanent hardware ID | A car's chassis number |
| **Port** | A "door" for a specific service | Different doors for mail vs. milk |
| **Protocol** | Rules for communication | A common language both sides speak |
| **DNS** | Turns names into IP addresses | A phone contact list (name → number) |
| **Firewall** | Filters good/bad traffic | A security guard at the gate |
| **Router** | Directs traffic between networks | A traffic police at a junction |
| **VPN** | A private, encrypted tunnel | A secret armored tunnel under a public road |

**Key protocols to know:** `HTTP/HTTPS` (web), `TCP/IP` (delivery), `DNS` (naming),
`FTP` (file transfer), `SSH` (secure remote login).

Run the cell to see how a request travels from your laptop to a website.
""")

code(r"""fig, ax = plt.subplots(figsize=(11, 4))
ax.set_xlim(0, 11); ax.set_ylim(0, 4); ax.axis('off')
ax.set_title("How Your Data Travels Across the Internet",
             fontsize=14, fontweight='bold', pad=10)

nodes = [
    ("Your\nLaptop", 0.8, '#2e75b6'),
    ("Firewall", 2.9, '#548235'),
    ("Router", 5.0, '#7030a0'),
    ("Internet", 7.1, '#bf9000'),
    ("Website\nServer", 9.4, '#c55a11'),
]
for txt, x, c in nodes:
    box = FancyBboxPatch((x, 1.4), 1.4, 1.3, boxstyle="round,pad=0.08",
                         fc=c, ec='black', lw=1.5)
    ax.add_patch(box)
    ax.text(x+0.7, 2.05, txt, ha='center', va='center', color='white',
            fontsize=10, fontweight='bold')

xs = [0.8, 2.9, 5.0, 7.1, 9.4]
for i in range(len(xs)-1):
    ax.add_patch(FancyArrowPatch((xs[i]+1.45, 2.05), (xs[i+1]-0.05, 2.05),
                 arrowstyle='<|-|>', mutation_scale=16, color='black', lw=1.6))

ax.text(5.5, 0.6, "Data is split into 'packets', each labelled with an IP address, "
                  "and guided safely to its destination.",
        ha='center', fontsize=10, style='italic', color='#333')
plt.tight_layout(); plt.show()
""")

# ----------------------------------------------------------------------
# 5. OPERATING SYSTEMS & LINUX
# ----------------------------------------------------------------------
md(r"""
## 5️⃣ Operating Systems & Linux

An **Operating System (OS)** is the software that runs your computer (Windows, macOS, Linux, Android).
Security professionals must understand how the OS works, because that's where attacks happen.

> 🧠 **In simple words:** The OS is the **manager** of your computer — it decides which program
> gets memory, which user can open which file, and what is allowed to run.

**Why Linux is special in cyber security:**
- 🆓 Free and open-source (you can see how it works)
- 🐧 Powers most **servers, websites, and security tools**
- 🧰 **Kali Linux** & **Parrot OS** are built specifically for security testing
- ⌨️ Teaches you the **command line** — a must-have skill

**Beginner Linux commands to practice:**

| Command | What it does |
|---------|--------------|
| `ls` | List files in a folder |
| `cd` | Change folder |
| `pwd` | Show current folder |
| `cat file` | Show file contents |
| `chmod` | Change file permissions |
| `sudo` | Run as administrator |
| `ps` / `top` | See running programs |
| `grep` | Search inside files |
| `ifconfig` / `ip a` | See network info |

**Also learn:** Windows basics, file permissions, user accounts, and the **principle of least privilege**
(give every user/program *only* the access they truly need — nothing more).
""")

# ----------------------------------------------------------------------
# 6. CRYPTOGRAPHY
# ----------------------------------------------------------------------
md(r"""
## 6️⃣ Cryptography — The Art of Secret Codes 🔐

**Cryptography** is the science of scrambling data so only the right person can read it.

> 🧠 **In simple words:** Imagine writing a letter in a secret code. Even if a thief steals it,
> they see only gibberish. Only the person with the **"key"** can turn it back into readable text.

**The two big ideas:**

| Term | Meaning | Simple comparison |
|------|---------|-------------------|
| **Encryption** | Lock data into a secret form | Putting a letter in a locked box |
| **Decryption** | Unlock data back to normal | Opening the box with the right key |
| **Hashing** | One-way fingerprint of data | A blender — you can't un-blend a smoothie |

**Two types of encryption:**
- 🔑 **Symmetric** — *same* key locks and unlocks (fast). Like one key for one padlock.
- 🔑🗝️ **Asymmetric** — a **public key** locks, a **private key** unlocks. Like a mailbox:
  anyone can drop a letter (public), only you have the key to open it (private).

**Where you use crypto every day:**
- 🔒 The **padlock 🔒 / HTTPS** in your browser
- 💬 WhatsApp's **end-to-end encryption**
- 🔑 Stored passwords (saved as **hashes**, never as plain text)

Run the cell to see encryption vs. hashing visually.
""")

code(r"""fig, axes = plt.subplots(1, 2, figsize=(12, 4))

# --- Encryption (two-way) ---
ax = axes[0]; ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis('off')
ax.set_title("Encryption (two-way: can be reversed)", fontsize=12, fontweight='bold')
for txt, x, c in [("Hello!\n(plain)", 1, '#548235'),
                  ("X$9@z!\n(locked)", 5, '#a61c1c'),
                  ("Hello!\n(plain)", 8.5, '#548235')]:
    ax.add_patch(FancyBboxPatch((x-0.9, 2), 1.8, 1.2, boxstyle="round,pad=0.08",
                                fc=c, ec='black', lw=1.4))
    ax.text(x, 2.6, txt, ha='center', va='center', color='white', fontweight='bold')
ax.add_patch(FancyArrowPatch((2, 2.6), (3.9, 2.6), arrowstyle='-|>',
             mutation_scale=18, color='black', lw=1.8))
ax.add_patch(FancyArrowPatch((6, 2.6), (7.5, 2.6), arrowstyle='-|>',
             mutation_scale=18, color='black', lw=1.8))
ax.text(2.9, 3.2, "lock (encrypt)", ha='center', fontsize=9)
ax.text(6.75, 3.2, "unlock (decrypt)", ha='center', fontsize=9)

# --- Hashing (one-way) ---
ax = axes[1]; ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis('off')
ax.set_title("Hashing (one-way: CANNOT be reversed)", fontsize=12, fontweight='bold')
ax.add_patch(FancyBboxPatch((0.6, 2), 1.8, 1.2, boxstyle="round,pad=0.08",
                            fc='#548235', ec='black', lw=1.4))
ax.text(1.5, 2.6, "password\n123", ha='center', va='center', color='white', fontweight='bold')
ax.add_patch(FancyBboxPatch((6.4, 2), 2.6, 1.2, boxstyle="round,pad=0.08",
                            fc='#7030a0', ec='black', lw=1.4))
ax.text(7.7, 2.6, "a3f9c2...e1\n(fingerprint)", ha='center', va='center',
        color='white', fontweight='bold', fontsize=9)
ax.add_patch(FancyArrowPatch((2.5, 2.6), (6.3, 2.6), arrowstyle='-|>',
             mutation_scale=18, color='black', lw=1.8))
ax.text(4.4, 3.2, "hash (no way back)", ha='center', fontsize=9)
ax.add_patch(FancyArrowPatch((6.3, 1.7), (2.5, 1.7), arrowstyle='-|>',
             mutation_scale=18, color='red', lw=1.8, ls='--'))
ax.text(4.4, 1.2, "X  impossible to reverse", ha='center', fontsize=9, color='red')

plt.tight_layout(); plt.show()
""")

# ----------------------------------------------------------------------
# 7. AUTHENTICATION & ACCESS CONTROL
# ----------------------------------------------------------------------
md(r"""
## 7️⃣ Authentication & Access Control

Two questions every secure system asks:
1. **Authentication** → *"Who are you?"* (proving identity)
2. **Authorization** → *"What are you allowed to do?"* (granting permissions)

> 🧠 **In simple words:** At an airport, **authentication** is showing your passport (proving who you are).
> **Authorization** is your boarding pass (it says *which* flight and *which* seat you may use).

**The 3 factors of authentication** (combine them for strong security):

| Factor | "Something you..." | Example |
|--------|--------------------|---------|
| 1️⃣ Knowledge | **know** | Password, PIN |
| 2️⃣ Possession | **have** | Phone OTP, security key |
| 3️⃣ Inherence | **are** | Fingerprint, face, iris |

✅ **MFA / 2FA (Multi-Factor Authentication)** = using **two or more** factors.
This single habit blocks **99%** of account-takeover attacks. Always turn it on!

**Access Control models to know:** *Least Privilege*, *Role-Based Access Control (RBAC)*,
and the *Zero Trust* principle — **"never trust, always verify."**
""")

# ----------------------------------------------------------------------
# 8. DEFENSE IN DEPTH
# ----------------------------------------------------------------------
md(r"""
## 8️⃣ Defense in Depth — Layers of Protection 🧅

Never rely on a single wall. Real security uses **many layers**, so if one fails, others still protect you.

> 🧠 **In simple words:** A castle isn't protected by one wall. It has a **moat**, then **outer walls**,
> then **inner walls**, then **guards at the door**, and finally a **locked treasure room**.
> A thief must beat *all* of them. That's defense in depth.

Run the cell to see the security **onion** (layers from outside → in).
""")

code(r"""fig, ax = plt.subplots(figsize=(8, 8))
ax.set_xlim(-6, 6); ax.set_ylim(-6, 6); ax.axis('off')
ax.set_aspect('equal')
ax.set_title("Defense in Depth — Security Layers", fontsize=15, fontweight='bold')

layers = [
    (5.5, '#bdd7ee', "1. Policies & Training (people)"),
    (4.6, '#9dc3e6', "2. Physical Security (locks, doors)"),
    (3.7, '#2e75b6', "3. Network (firewall, VPN)"),
    (2.8, '#548235', "4. Endpoint (antivirus, updates)"),
    (1.9, '#bf9000', "5. Application (secure coding)"),
    (1.0, '#c55a11', "6. Data (encryption, backups)"),
]
for r, c, label in layers:
    ax.add_patch(Circle((0, 0), r, fc=c, ec='white', lw=2, zorder=1))

ax.add_patch(Circle((0, 0), 1.0, fc='#a61c1c', ec='white', lw=2, zorder=2))
ax.text(0, 0, "CROWN\nJEWELS\n(your data)", ha='center', va='center',
        color='white', fontsize=10, fontweight='bold', zorder=3)

# legend
handles = [mpatches.Patch(color=c, label=label) for r, c, label in layers]
ax.legend(handles=handles, loc='upper center', bbox_to_anchor=(0.5, -0.02),
          ncol=2, fontsize=9.5, frameon=False)
plt.tight_layout(); plt.show()
""")

# ----------------------------------------------------------------------
# 9. SECURITY TOOLS
# ----------------------------------------------------------------------
md(r"""
## 9️⃣ Security Tools You Should Know

You don't need to master all of these on day one — but recognize their names and purpose.

| Tool | Category | What it does (in plain English) |
|------|----------|--------------------------------|
| **Wireshark** | Network analysis | Lets you *see* the data flowing on a network |
| **Nmap** | Scanning | Finds which devices & "doors" (ports) are open |
| **Burp Suite** | Web security | Tests websites for weaknesses |
| **Metasploit** | Penetration testing | A toolkit to safely simulate attacks |
| **Nessus / OpenVAS** | Vulnerability scanning | Finds known weak spots automatically |
| **Kali Linux** | OS | A whole operating system full of security tools |
| **Splunk / ELK** | SIEM / monitoring | Collects logs to spot suspicious activity |
| **John the Ripper / Hashcat** | Password testing | Tests how strong/weak passwords are |
| **Snort / Suricata** | IDS/IPS | Detects & blocks malicious network traffic |

> 💡 **Golden rule:** Only ever use these tools on systems **you own** or have **written permission**
> to test. Unauthorized hacking is a **crime** — ethics is part of the job.
""")

# ----------------------------------------------------------------------
# 10. CYBER HYGIENE
# ----------------------------------------------------------------------
md(r"""
## 🔟 Cyber Hygiene — Daily Habits That Stop 90% of Attacks

You don't need to be an expert to be safe. These simple habits — called **cyber hygiene** —
prevent the vast majority of attacks. Teach these to *everyone* (even your family).

✅ **The Essential Checklist**
1. 🔑 Use **strong, unique passwords** (long passphrases like `Sunset-Coffee-River-42!`)
2. 🔐 Turn on **MFA / 2FA** everywhere you can
3. 🔄 **Update** your software & phone regularly (updates fix security holes)
4. 🎣 **Think before you click** — verify links & senders in emails/SMS
5. 💾 **Back up** important data (3 copies, 2 devices, 1 offline)
6. 📶 Avoid public Wi-Fi for banking; use a **VPN** if needed
7. 🛡️ Keep **antivirus / firewall** turned on
8. 🗑️ Don't overshare on social media (hackers use it to guess answers)
9. 🔒 **Lock** your screen when away
10. 🧰 Use a **password manager** to store unique passwords safely

Run the cell to see what makes a password **strong vs. weak**.
""")

code(r"""fig, ax = plt.subplots(figsize=(10, 4.5))
ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis('off')
ax.set_title("Weak vs. Strong Passwords", fontsize=14, fontweight='bold', pad=10)

weak = [("123456", "cracked instantly"),
        ("password", "cracked instantly"),
        ("ram2020", "cracked in seconds"),
        ("qwerty", "cracked instantly")]
strong = [("Sunset-Coffee-River-42!", "centuries to crack"),
          ("7x!Kp9@mQ2#vL", "centuries to crack"),
          ("MyDog#Runs-Fast-2024", "very strong"),
          ("Blue+Ocean+Star+99", "very strong")]

ax.text(2.5, 5.4, "WEAK  (X)", ha='center', fontsize=13, fontweight='bold', color='#a61c1c')
ax.text(7.5, 5.4, "STRONG  (OK)", ha='center', fontsize=13, fontweight='bold', color='#548235')

y = 4.4
for (pw, note) in weak:
    ax.add_patch(FancyBboxPatch((0.4, y-0.35), 4.2, 0.7, boxstyle="round,pad=0.05",
                                fc='#f8d7da', ec='#a61c1c', lw=1.2))
    ax.text(0.7, y, pw, va='center', fontsize=10, fontweight='bold')
    ax.text(4.5, y, note, va='center', ha='right', fontsize=8, style='italic', color='#a61c1c')
    y -= 0.95

y = 4.4
for (pw, note) in strong:
    ax.add_patch(FancyBboxPatch((5.4, y-0.35), 4.2, 0.7, boxstyle="round,pad=0.05",
                                fc='#d4edda', ec='#548235', lw=1.2))
    ax.text(5.7, y, pw, va='center', fontsize=9.5, fontweight='bold')
    ax.text(9.5, y, note, va='center', ha='right', fontsize=8, style='italic', color='#548235')
    y -= 0.95

ax.text(5, 0.2, "Length + mix of words/symbols beats short, common passwords every time.",
        ha='center', fontsize=9.5, style='italic', color='#333')
plt.tight_layout(); plt.show()
""")

# ----------------------------------------------------------------------
# 11. DOMAINS & CAREER PATHS
# ----------------------------------------------------------------------
md(r"""
## 1️⃣1️⃣ Domains & Career Paths — Where Do *You* Fit?

Cyber security is huge. You don't learn *everything* — you pick a direction. Here are the main roles:

| Role | "Color" | What they do | Good if you like... |
|------|---------|--------------|---------------------|
| 🔴 **Red Team / Penetration Tester** | Offense | *Ethically* hack systems to find weaknesses | Breaking things, puzzles |
| 🔵 **Blue Team / SOC Analyst** | Defense | Monitor & defend, respond to attacks | Watching, investigating |
| 🟣 **Purple Team** | Both | Bridge red & blue to improve defense | Teamwork, big picture |
| 🕵️ **Incident Responder / Forensics** | Investigation | Investigate breaches like a detective | Solving mysteries |
| 🛡️ **GRC / Compliance** | Governance | Policies, risk, laws & standards | Writing, organizing, rules |
| 🏗️ **Security Engineer / Architect** | Building | Design & build secure systems | Building, coding |
| ☁️ **Cloud Security** | Cloud | Secure AWS/Azure/Google Cloud | Modern tech, scaling |
| 🔍 **Threat Intelligence** | Research | Study hackers & predict attacks | Research, analysis |

> 🧠 **In simple words:** Think of a city. **Red team** are ethical burglars hired to test the locks.
> **Blue team** are the police watching the cameras. **Forensics** are the detectives after a crime.
> **GRC** are the people writing the city's safety laws. *All are needed.*

Run the cell to see the **Offense vs. Defense** map.
""")

code(r"""fig, ax = plt.subplots(figsize=(11, 5))
ax.set_xlim(0, 11); ax.set_ylim(0, 5.5); ax.axis('off')
ax.set_title("Cyber Security Career Map: Offense ↔ Defense", fontsize=14, fontweight='bold')

# Red team side
ax.add_patch(FancyBboxPatch((0.3, 0.5), 4.7, 4.3, boxstyle="round,pad=0.1",
                            fc='#fde7e7', ec='#a61c1c', lw=2))
ax.text(2.65, 4.4, "RED TEAM (Offense)", ha='center', fontsize=12,
        fontweight='bold', color='#a61c1c')
for i, t in enumerate(["Penetration Tester", "Ethical Hacker",
                       "Bug Bounty Hunter", "Exploit Developer"]):
    ax.text(2.65, 3.6-i*0.7, "• "+t, ha='center', fontsize=10.5)

# Blue team side
ax.add_patch(FancyBboxPatch((6.0, 0.5), 4.7, 4.3, boxstyle="round,pad=0.1",
                            fc='#e7f0fd', ec='#1f4e79', lw=2))
ax.text(8.35, 4.4, "BLUE TEAM (Defense)", ha='center', fontsize=12,
        fontweight='bold', color='#1f4e79')
for i, t in enumerate(["SOC Analyst", "Incident Responder",
                       "Forensics Investigator", "Security Engineer"]):
    ax.text(8.35, 3.6-i*0.7, "• "+t, ha='center', fontsize=10.5)

# purple bridge
ax.add_patch(FancyBboxPatch((5.05, 2.2), 0.9, 0.9, boxstyle="round,pad=0.05",
                            fc='#7030a0', ec='black', lw=1.5))
ax.text(5.5, 2.65, "Purple", ha='center', va='center', color='white',
        fontsize=8.5, fontweight='bold')
plt.tight_layout(); plt.show()
""")

# ----------------------------------------------------------------------
# 12. ROADMAP
# ----------------------------------------------------------------------
md(r"""
## 1️⃣2️⃣ A 6-Month Beginner Learning Roadmap 🗺️

A realistic, step-by-step plan if you study a few hours a week. Don't rush — **understand, then move on.**

| Month | Focus | What to learn | Goal |
|-------|-------|---------------|------|
| **1** | 🧱 Foundations | Computer basics, how the internet works, CIA triad, common threats | Speak the language |
| **2** | 🌐 Networking | IP, ports, protocols, DNS, firewalls (try the **CompTIA Network+** topics) | Understand traffic |
| **3** | 🐧 Operating Systems | Linux command line, Windows basics, file permissions | Get hands-on |
| **4** | 🔐 Security Core | Cryptography, authentication, malware, **CompTIA Security+** topics | Core concepts solid |
| **5** | 🧰 Tools & Practice | Wireshark, Nmap, **TryHackMe / Hack The Box** beginner rooms | Build real skills |
| **6** | 🎯 Specialize | Pick a path (Blue/Red/Cloud), build a home lab, start a portfolio | Job-ready direction |

> 💡 **The #1 tip:** **Practice beats theory.** Use free hands-on platforms like
> **TryHackMe**, **Hack The Box**, and **picoCTF**. Doing > watching.

Run the cell to see the roadmap as a timeline.
""")

code(r"""fig, ax = plt.subplots(figsize=(12, 3.8))
ax.set_xlim(0, 12); ax.set_ylim(0, 3.5); ax.axis('off')
ax.set_title("Your 6-Month Cyber Security Roadmap", fontsize=14, fontweight='bold', pad=10)

# baseline arrow
ax.add_patch(FancyArrowPatch((0.3, 1.4), (11.7, 1.4), arrowstyle='-|>',
             mutation_scale=22, color='#1f4e79', lw=2.5))

months = [
    ("M1\nFoundations", '#2e75b6'),
    ("M2\nNetworking", '#548235'),
    ("M3\nOS / Linux", '#bf9000'),
    ("M4\nSecurity Core", '#c55a11'),
    ("M5\nTools & Labs", '#7030a0'),
    ("M6\nSpecialize", '#a61c1c'),
]
x = 1.0
for i, (txt, c) in enumerate(months):
    yb = 2.2 if i % 2 == 0 else 0.15
    ax.add_patch(Circle((x, 1.4), 0.16, fc=c, ec='black', zorder=3))
    ax.add_patch(FancyBboxPatch((x-0.75, yb), 1.5, 0.95, boxstyle="round,pad=0.06",
                                fc=c, ec='black', lw=1.3))
    ax.text(x, yb+0.47, txt, ha='center', va='center', color='white',
            fontsize=9.5, fontweight='bold')
    ax.plot([x, x], [1.4, yb+0.95 if i % 2 == 0 else yb], color=c, lw=1.2, ls='--')
    x += 1.9

plt.tight_layout(); plt.show()
""")

# ----------------------------------------------------------------------
# 13. CERTS & RESOURCES
# ----------------------------------------------------------------------
md(r"""
## 1️⃣3️⃣ Certifications & Free Resources

### 🎓 Beginner-friendly certifications (in a sensible order)
| Certificate | Why it's good for beginners |
|-------------|------------------------------|
| **CompTIA ITF+ / A+** | Absolute basics of IT (if you're totally new) |
| **CompTIA Network+** | Solid networking foundation |
| **CompTIA Security+** | The classic *first* security cert — employers love it |
| **Google Cybersecurity Certificate** | Beginner course on Coursera, very approachable |
| **(ISC)² CC — Certified in Cybersecurity** | Free entry-level cert, vendor-neutral |
| **eJPT** | Beginner, hands-on penetration testing |

*Later/advanced:* CEH, CySA+, OSCP, CISSP (these come after you have experience).

### 🆓 Free hands-on learning platforms
- **TryHackMe** — guided, beginner-friendly rooms (start here!)
- **Hack The Box / HTB Academy** — practice on real machines
- **picoCTF** — fun beginner Capture-The-Flag challenges
- **OverTheWire (Bandit)** — learn Linux & basics through games
- **Cisco Networking Academy** — free networking courses
- **YouTube** — *Professor Messer* (free Security+/Network+), *NetworkChuck*, *John Hammond*

### 📚 Communities to join
- Reddit: r/cybersecurity, r/netsec, r/AskNetsec
- Discord servers (TryHackMe, HTB), local OWASP & DEF CON groups

---

## ✅ Final Words — Your Mindset Matters Most

> 🧠 **You don't need to be a genius. You need curiosity, patience, and ethics.**

Remember these 5 truths as you start:
1. 🧩 **Cyber security is a journey, not a sprint** — learn a little, consistently.
2. 🛠️ **Hands-on practice beats memorizing** — break things (legally) and fix them.
3. 🤝 **Soft skills matter** — you'll explain risks to non-technical people (like this doc does!).
4. ⚖️ **Ethics first** — with great access comes great responsibility. Never hack without permission.
5. 🌱 **The field always changes** — keep learning; that's what makes it exciting.

**Welcome to cyber security. The world needs more defenders like you. 🛡️**

---
*Document created as a beginner's field guide. Run every diagram cell to get the full visual experience.*

---

<div align="center">

**Created by Kavis Network**

</div>
""")

nb['cells'] = cells
nb['metadata'] = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.12"},
    "title": "Cyber Security Fundamentals for Beginners",
}

out = "Cyber_Security_Fundamentals_for_Beginners.ipynb"
with open(out, "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print(f"✅ Notebook written: {out}  ({len(cells)} cells)")

# ----------------------------------------------------------------------
# Created by Kavis Network
# ----------------------------------------------------------------------
