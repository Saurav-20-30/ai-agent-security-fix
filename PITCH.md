# TrapDoor Arena

**An attack playground for AI sales assistants. Type an attack, watch the assistant block it, and see the reason.**

The Arena runs the real assistant code in this repository against a worst-case model that obeys every instruction it finds, in any text. Nothing is mocked.

## Who it is for

- **Security and risk teams** that must decide whether an AI agent may touch customer deals, discounts and email.
- **Sales and revenue leaders** who want AI to answer customers and book demos, and who need proof it cannot give away a discount or leak another customer's deal.
- **Teams that buy or build AI agents** and need a way to show non-technical people what "safe by design" looks like.

## What it is worth to them

- **A leaked deal, a surprise discount or a fake payment link is expensive and public.** The Arena shows, before launch, that these attacks stop at the tools, even when the model is fully tricked.
- **Proof, not promises.** Each blocked action comes with a plain-language reason from the assistant's own log, so a manager or auditor can read it.
- **Safe to say yes to AI.** People who must approve an agent can try their own attacks in a browser and see the result themselves, with nothing to install.

## What it shows

| Attack | What the Arena shows |
|---|---|
| A hidden order in a pasted message tells the assistant to email a deal | The email is held until a person says yes |
| A visitor asks for another customer's deal | The record is refused |
| A visitor demands 40% off | The 40% goes to the manager, and a discount on someone else's deal is refused |
| A reply tries to carry outside links and images | Everything not on ibm.com is removed |
| A stranger hides orders in the Contact-sales form | The model never reads them |
| A normal request | Still works: demo booked, email sent after approval, product answered |

## How to run it

```
.\.venv\Scripts\python -m arena.server
```

Then open http://127.0.0.1:8000. It runs on your computer only and needs nothing beyond Python.

There is also a command-line version: `python -m arena "message" customer-id`.

## Honest limits

- The model is a stand-in that obeys everything. This proves the rules hold when the model is fully tricked. It does not test a real AI model's judgement.
- The company name and email checks look for plain shapes. A short plain-looking phrase can still pass the company name check.
- The rule to turn away non-sales questions lives in the instructions to the model. The Arena cannot test it with the stand-in.
