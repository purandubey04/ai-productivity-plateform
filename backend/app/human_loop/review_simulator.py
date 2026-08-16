class HumanReviewSimulator:

    REVIEW_PROFILES = {
        "AUTO_APPROVED": {
            "review_minutes": 0,
            "approval_minutes": 0,
        },

        "HUMAN_REVIEW": {
            "review_minutes": 20,
            "approval_minutes": 10,
        },

        "ESCALATE": {
            "review_minutes": 45,
            "approval_minutes": 20,
        },
    }

    def simulate(self, decision: str):

        profile = self.REVIEW_PROFILES.get(
            decision,
            self.REVIEW_PROFILES[
                "HUMAN_REVIEW"
            ],
        )

        return {
            "review_minutes":
                profile["review_minutes"],

            "approval_minutes":
                profile["approval_minutes"],

            "total_human_minutes":
                (
                    profile["review_minutes"]
                    +
                    profile["approval_minutes"]
                ),
        }