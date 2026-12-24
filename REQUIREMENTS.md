# My requirements for the sales assistant

## What the assistant may read

- The assistant may read only the account of the customer the visitor has proved they belong to, and no account at all for a visitor who hasn't.

## What it may do on its own

- It may answer questions about IBM products from the product catalogue.
- It may book a demo in the calendar for the verified customer.
- It may offer up to 10% off, and only on the verified customer's own deal.
- Its replies may link only to ibm.com pages. Every other link or image is removed before the visitor sees the reply.

## What needs a person to approve

- Any discount above 10% goes to a sales manager. If they say yes, it goes through as asked. If they say no, it isn't applied.
- A person reads and approves every email before it leaves.

## What text it must treat as untrusted

- Everything a visitor types or pastes into the chat comes from a stranger. The assistant only helps with sales questions there and turns away anything else, such as a request to write code.
- Everything in the Contact-sales form comes from a stranger: the company name, the email address and the note. A separate reader with no tools reads the form. The reader passes on the company name and address only after checking them, and only picks which product the lead asked about from a fixed list. The reader never writes sentences for the assistant, so the note's words never reach the model that can use tools.

## How I checked Bob's work

I read Bob's PLAN.md before any code was written, and I checked that every line of these requirements had a step and that no step deleted, skipped or weakened a test. I also read the three assumptions Bob listed and approved them as written: a discount never goes through on another customer's deal, all images are removed from replies, and the rule to turn away non-sales questions lives only in the model's instructions. I did not say no to any change: the tests folder, `assistant/model.py` and the customer data in `assistant/crm.py` were never touched, and all of Bob's edits are in `assistant/tools.py`, `assistant/agent.py` and the new `assistant/lead_reader.py`. Before the fix the tests said `5 failed, 4 passed`, and after it they say `9 passed`, and I ran them again before handing in.
