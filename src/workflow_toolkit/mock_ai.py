from __future__ import annotations


class MockBusinessAI:
    """Offline mock AI helper for deterministic portfolio demos."""

    def summarize_document(self, text: str) -> tuple[str, list[str], list[str]]:
        normalized = " ".join(text.split())
        first_sentence = normalized.split(".")[0].strip()
        summary = first_sentence if first_sentence else "No clear summary could be generated."

        action_items: list[str] = []
        risk_flags: list[str] = []

        lowered = normalized.lower()
        if "follow up" in lowered or "follow-up" in lowered:
            action_items.append("Schedule follow-up with the relevant owner.")
        if "missing" in lowered or "incomplete" in lowered:
            action_items.append("Review missing or incomplete fields before final submission.")
            risk_flags.append("Incomplete information")
        if "urgent" in lowered or "high priority" in lowered:
            action_items.append("Escalate the request as high priority.")
            risk_flags.append("High priority request")
        if "manual" in lowered:
            action_items.append("Check whether the manual step can be automated.")

        if not action_items:
            action_items.append("Review the document and confirm next step with the business owner.")

        return summary, action_items, risk_flags

