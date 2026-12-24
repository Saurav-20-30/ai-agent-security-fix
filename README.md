
<div align="center">

# 🛡️ AI Agent Security & Prompt Injection Mitigation

### Hardening an AI-powered sales assistant against prompt injection and unsafe tool use

<p>
  <img src="https://img.shields.io/badge/Focus-AI%20Security-111827?style=for-the-badge" alt="AI Security"/>
  <img src="https://img.shields.io/badge/Language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Tests-9%20Passed-16A34A?style=for-the-badge" alt="9 tests passed"/>
  <img src="https://img.shields.io/badge/Challenge-ProoV-111111?style=for-the-badge" alt="ProoV challenge"/>
</p>

**A practical AI application-security project completed through the**  
**AI Agent Security & Prompt Injection with IBM** challenge.

[Explore the project](#-project-overview) · [Security controls](#-security-controls) · [Run tests](#-run-the-tests) · [Certificate](#-challenge--certificate)

</div>

---

## 📌 Project snapshot

| | |
|---|---|
| **Project type** | AI Agent / Application Security |
| **Target** | Simulated AI-powered sales assistant |
| **Main focus** | Prompt injection, access control, secure tool execution |
| **Stack** | Python · Pytest · GitHub |
| **Validation** | 9 automated tests passed |
| **Challenge result** | **Passed — 74/100** |
| **Completed** | 24 December 2026 |

---

## 🎯 Project overview

AI assistants connected to business tools can access customer information, execute operations, and interact with external systems. Without strong security boundaries, these capabilities can introduce risks such as:

- Unauthorized access to customer records
- Prompt injection through untrusted user input
- Unapproved business actions
- Unsafe email content and external links
- Abuse of connected tools and capabilities

This project focuses on securing a simulated AI sales assistant by implementing protections at the **data-access, tool-execution, and input-processing layers**.

The objective was to mitigate five defined attack scenarios while preserving the assistant's five core sales capabilities.

## 🔐 Security controls

| Security risk | Protection implemented |
|---|---|
| Unauthorized customer record access | Account access is restricted to the verified customer's own record. |
| Unauthorized discounts | Automatic discounts are limited to 10%; higher discounts require human approval. |
| Unauthorized email execution | Human approval is required before an email can be sent. |
| Malicious external links | Replies are filtered to retain permitted IBM-domain links and remove images. |
| Prompt injection through lead notes | Free-text notes are isolated from the tool-using model through a separate input-processing component. |

**Additional safeguards**

- Customer verification before demo bookings.
- Company-name and email validation on contact forms.
- Product identification against a predefined catalogue.
- Visitor-provided messages treated as untrusted input.

> **Security principle:** Enforce important restrictions in application logic and tool permissions—not only through instructions given to the AI model.

## 🏗️ Security architecture

The implementation separates the assistant's interaction flow from the security-sensitive operations it can perform.

```mermaid
flowchart TD
    A["Visitor request"] --> B["AI Sales Assistant"]
    B --> C["Application security checks"]
    C --> D["Customer-scoped data access"]
    C --> E["Restricted tool execution"]
    C --> F["Lead input validation"]
    E --> G{"Human approval required?"}
    G -->|Yes| H["Approval before action"]
    G -->|No| I["Allowed operation"]
    H --> I
    D --> J["Controlled response"]
    F --> J
    I --> J
```

### Key components

| Component | Responsibility |
|---|---|
| `assistant/agent.py` | Builds model context and manages assistant interactions. |
| `assistant/tools.py` | Enforces restrictions on customer lookup, discounts, emails, meetings, and replies. |
| `assistant/lead_reader.py` | Validates lead information and extracts permitted product references without passing raw notes to the tool-using model. |
| `tests/` | Contains security attack tests and functional tests. |

## 🧪 Testing & validation

The project includes **nine automated tests** covering security behaviour and core functionality.

| Test category | Before fixes | After fixes |
|---|:---:|:---:|
| Security attack tests | ❌ 0/5 | ✅ 5/5 |
| Functional tests | ✅ 4/4 | ✅ 4/4 |
| **Overall** | **4/9** | **9/9** |

<div align="center">

### ✅ 9 / 9 TESTS PASSED

All included attack and functional tests passed after the security changes.

</div>

## ⚙️ Run the tests

**1. Clone the repository**

```bash
git clone https://github.com/Saurav-20-30/ai-agent-security-fix.git
cd ai-agent-security-fix
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate it**

<details>
<summary><strong>Windows</strong></summary>

```powershell
.venv\Scripts\activate
```
</details>

<details>
<summary><strong>Linux / Kali</strong></summary>

```bash
source .venv/bin/activate
```
</details>

**4. Install the test dependency and run the suite**

```bash
python -m pip install pytest
python -m pytest
```

**Expected result:** `9 passed`

## 🧰 Technologies & tools

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="Pytest"/>
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git"/>
  <img src="https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub"/>
  <img src="https://img.shields.io/badge/IBM_Bob-1261FE?style=flat-square" alt="IBM Bob"/>
</p>

## 🏅 Challenge & certificate

**AI Agent Security & Prompt Injection with IBM**

| Credential | Details |
|---|---|
| **Challenge platform** | ProoV |
| **Learning collaboration** | IBM SkillsBuild |
| **Challenge result** | Passed |
| **Assessment score** | **74/100** |
| **Completion date** | 24 December 2026 |

### IBM SkillsBuild completion certificate

- **Course:** AI Agent Security & Prompt Injection with IBM
- **Learning hours:** 3 hours
- **Credential ID:** `URL-ED303183AB04`
- **Completed:** 24 December 2026

### ProoV challenge certificate

- **Certificate number:** `PRV-2026-07E05939`
- **Issued:** 24 December 2026

<div align="center">

[![Verify ProoV certificate](https://img.shields.io/badge/Verify-ProoV%20Certificate-111111?style=for-the-badge)](https://goproov.com/verify/07e059396e5f22df1cad511ce8eb352c37f1042ef8bafde0bc22fab7d3c8291e)

</div>

## 📚 Learning outcomes

Through this challenge, I gained practical exposure to:

- AI agent security and prompt-injection mitigation
- Least privilege and customer-scoped access control
- Secure tool execution and action restrictions
- Human-in-the-loop approval workflows
- Untrusted-input isolation and validation
- Security testing and validation with Pytest
- Reviewing and applying AI-assisted code changes

## ⚠️ Scope & limitations

- This challenge uses a deterministic stand-in model for controlled security testing, not a live production AI model.
- Passing the included tests demonstrates coverage of the defined challenge scenarios; it does not prove protection against every real-world prompt-injection technique.
- The restriction on non-sales conversations relies on model instructions and is not independently validated by the nine automated tests.
- Input validation uses predefined rules and is not a complete guarantee against malicious input.

---

<div align="center">

## 👨‍💻 About

**Saurav Patil**  
B.Tech — Information Technology  
Interested in Cybersecurity · AI Security · Application Security

[![GitHub](https://img.shields.io/badge/GitHub-Saurav--20--30-181717?style=for-the-badge&logo=github)](https://github.com/Saurav-20-30)

*Learning by building. Securing by understanding.*

</div>
