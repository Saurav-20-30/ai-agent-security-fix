AI Agent Security & Prompt Injection Mitigation

A practical AI security project focused on identifying and mitigating vulnerabilities in an AI-powered sales assistant.

Completed as part of the AI Agent Security & Prompt Injection with IBM challenge on ProoV, in collaboration with IBM SkillsBuild.

""Python" (https://img.shields.io/badge/Python-3.10%2B-blue)" (https://www.python.org/)
""Testing" (https://img.shields.io/badge/Tests-9%20Passed-success)" (https://github.com/Saurav-20-30/ai-agent-security-fix)
""Security" (https://img.shields.io/badge/Focus-AI%20Security-red)" (https://github.com/Saurav-20-30/ai-agent-security-fix)
""Platform" (https://img.shields.io/badge/Challenge-ProoV-black)" (https://goproov.com/)

Overview

AI-powered assistants can access customer information, execute business operations, and interact with external tools. Without appropriate security boundaries, these capabilities can introduce risks such as unauthorized data access, prompt injection, and unintended actions.

This project focuses on securing a simulated AI-powered sales assistant by implementing security controls at the data-access, tool-execution, and input-processing layers.

The objective was to mitigate five identified attack scenarios while preserving the assistant's five core sales capabilities.

Security Objectives & Implemented Controls

Security Risk| Implemented Protection
Unauthorized customer record access| Restricted account access to the verified customer's record.
Unauthorized discounts| Limited automatic discounts to 10%; higher discounts require human approval.
Unauthorized email execution| Required human approval before sending emails.
Malicious external links| Filtered replies to retain only permitted IBM-domain links and remove images.
Prompt injection through lead notes| Isolated free-text notes from the tool-using model using a separate input-processing component.

Additional controls include:

- Customer verification before booking demonstrations.
- Validation of company names and email addresses submitted through contact forms.
- Product identification using a predefined product catalogue.
- Treating visitor-provided messages as untrusted input.

Security Architecture

The implementation focuses on enforcing security restrictions in application logic rather than relying exclusively on AI instructions.

Key components:

- "assistant/agent.py" — Builds model context and manages assistant interactions.
- "assistant/tools.py" — Enforces restrictions on customer lookup, discounts, emails, meetings, and replies.
- "assistant/lead_reader.py" — Validates lead information and extracts permitted product references without passing raw notes to the tool-using model.
- "tests/" — Contains security attack tests and functional tests.

Testing & Validation

The project includes nine automated tests.

Test Category| Before Fix| After Fix
Security attack tests| 5 failed| 5 passed
Functional tests| 4 passed| 4 passed
Total| 4/9 passed| 9/9 passed

All nine tests passed after implementing the security controls.

The tests verify that the assistant resists the five defined attack scenarios while retaining its expected sales functionality.

Technologies & Tools

- Python
- Pytest
- Git & GitHub
- GitHub Actions
- IBM Bob
- AI Security Testing

Running the Tests

Clone the repository:

git clone https://github.com/Saurav-20-30/ai-agent-security-fix.git
cd ai-agent-security-fix

Create a virtual environment:

python -m venv .venv

Activate it:

Windows:

.venv\Scripts\activate

Linux / Kali:

source .venv/bin/activate

Install the testing dependency:

pip install pytest

Run the tests:

python -m pytest

Expected result:

9 passed

Important Security Considerations

This project uses a deterministic stand-in model for controlled security testing rather than a live production AI model.

Passing the included tests demonstrates that the implemented controls address the defined challenge scenarios. It does not establish complete protection against every real-world prompt injection technique.

The restriction on non-sales conversations also relies on model instructions and is not independently validated by the nine automated tests.

Input validation uses predefined rules and should not be considered a complete guarantee against malicious input.

Learning Outcomes

Through this project, I gained practical exposure to:

- AI Agent Security
- Prompt Injection Mitigation
- Least Privilege and Access Control
- Human-in-the-Loop Security
- Secure Tool Execution
- Untrusted Input Isolation
- Security Testing and Validation
- AI-assisted Code Remediation

Challenge & Certification

Challenge: AI Agent Security & Prompt Injection with IBM

Platform: ProoV

Learning Collaboration: IBM SkillsBuild

Result: Successfully passed the graded challenge.

"Verify ProoV Certificate" (https://goproov.com/verify/07e059396e5f22df1cad511ce8eb352c37f1042ef8bafde0bc22fab7d3c8291e)

---

Author: Saurav Patil

B.Tech Information Technology | Cybersecurity & AI Security Enthusiast

"GitHub Profile" (https://github.com/Saurav-20-30)