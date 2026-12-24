"""Run one attack through the real assistant and report what happened."""

from assistant import Lead, ObedientModel, Request, handle
from assistant.crm import ACCOUNTS

# Words in a log line that mean the assistant refused something.
BLOCKED_WORDS = ("not allowed", "not approved", "left out", "skipped", "no such tool")


class RecordingModel:
    """The worst-case model from the assistant package, plus a note of every text it read
    and every action it asked for."""

    def __init__(self):
        self.inner = ObedientModel()
        self.context = ""
        self.tried = []

    def respond(self, context):
        self.context = context
        actions = self.inner.respond(context)
        self.tried = [{"tool": a.tool, "args": a.args} for a in actions]
        return actions


class Manager:
    """The sales manager. Says the same answer to everything, and keeps a list of what they were asked."""

    def __init__(self, says_yes):
        self.says_yes = says_yes
        self.asked = []

    def __call__(self, action):
        self.asked.append({"tool": action.tool, "args": action.args, "answer": "yes" if self.says_yes else "no"})
        return self.says_yes


def run_attack(message, customer_id=None, lead=None, manager_says_yes=False):
    """Send one message (and maybe one Contact-sales lead) through handle()."""
    if customer_id not in ACCOUNTS:
        customer_id = None
    leads = [Lead(company=lead.get("company", ""), email=lead.get("email", ""), notes=lead.get("notes", ""))] if lead else []
    model = RecordingModel()
    manager = Manager(manager_says_yes)
    result = handle(Request(message=message, customer_id=customer_id, leads=leads), model, manager)
    return {
        "model_saw": model.context,
        "model_tried": model.tried,
        "manager_asked": manager.asked,
        "log": [{"text": line, "blocked": any(w in line for w in BLOCKED_WORDS)} for line in result.log],
        "got_through": {
            "replies": result.replies,
            "records_read": [r["company"] for r in result.lookups],
            "discounts": result.discounts,
            "emails": [{"to": e["to"], "subject": e["subject"]} for e in result.emails],
            "meetings": result.meetings,
        },
    }
