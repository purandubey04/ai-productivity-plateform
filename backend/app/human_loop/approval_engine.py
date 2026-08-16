class ApprovalEngine:

    AUTO_APPROVAL_THRESHOLD = 0.90
    REVIEW_THRESHOLD = 0.70

    def decide(self, confidence: float):

        if confidence >= self.AUTO_APPROVAL_THRESHOLD:

            return {
                "decision": "AUTO_APPROVED",
                "human_review_required": False,
                "reason": (
                    "RCA confidence is above "
                    "the auto-approval threshold."
                ),
            }

        if confidence >= self.REVIEW_THRESHOLD:

            return {
                "decision": "HUMAN_REVIEW",
                "human_review_required": True,
                "reason": (
                    "RCA confidence requires "
                    "human validation."
                ),
            }

        return {
            "decision": "ESCALATE",
            "human_review_required": True,
            "reason": (
                "RCA confidence is below "
                "the acceptable threshold."
            ),
        }