  # 🛡️ PhishGuard System

A lightweight, rule-based phishing URL detection system built with Python to perform static threat analysis on web links.

---

### 🌟 Features & Capabilities

**PhishGuard** analyzes suspicious links through a comprehensive set of security rules, including:
* ✅ **IP Address Detection:** Identifies URLs using raw IP addresses instead of domain names.
* ✅ **Obfuscation Analysis:** Detects hidden redirection symbols like `@` and internal `//`.
* ✅ **Keyword Scanning:** Flags high-risk keywords such as `login`, `verify`, `banking`, and `password`.
* ✅ **Port & TLD Inspection:** Checks for non-standard web ports and high-risk top-level domains.
* ✅ **Structure Metrics:** Evaluates deep subdomain chaining and excessive URL lengths.
* ✅ **Risk Score Engine:** Calculates a weighted risk percentage and categorizes links (`Safe` / `Suspicious` / `High Risk`).

---

### 🧠 Key Engineering Learnings

Building this project provided hands-on experience in static security analysis, including:
* ✔️ Engineering threat scoring logic before writing execution code.
* ✔️ Implementing a weighted heuristic scoring system for risk assessment.
* ✔️ Handling input validation and critical edge cases cleanly.
* ✔️ Writing modular, maintainable code ready for future scalability.

---

### 💻 Tech Stack & Libraries

* **Language:** Python 3
* **Networking & Parsing:** `urllib`, `ipaddress`
* **CLI Styling:** `pyfiglet`, `termcolor`
* **Core Architecture:** Rule-Based Static Analysis Logic

---

### 🚀 Future Roadmap

* [ ] Refactor codebase using Object-Oriented Programming (OOP) principles.
* [ ] Integrate live Threat Intelligence APIs (e.g., VirusTotal & Google Safe Browsing).
* [ ] Add automated URL unshortening support (`bit.ly`, `tinyurl`).
* [ ] Develop a graphical user interface (GUI) or web interface.

---

### 📜 Disclaimer
*This tool is developed for educational purposes and initial link safety checking only.*
