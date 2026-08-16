from typing import Any


class ManualBaseline:

    """
    Enterprise manual RCA process baseline.

    This represents the traditional incident
    investigation process performed by human
    ITSM / SRE / Operations resources.
    """

    STEPS: list[dict[str, Any]] = [

        {
            "sequence": 1,
            "step_id": "manual_01",
            "name": "Incident Intake",
            "enterprise_name": "Incident Intake & Registration",
            "description": (
                "Incident is received, registered and "
                "initially classified."
            ),
            "role": "Service Desk Analyst",
            "duration_minutes": 15,
        },

        {
            "sequence": 2,
            "step_id": "manual_02",
            "name": "Severity Assessment",
            "enterprise_name": "Severity & Business Impact Assessment",
            "description": (
                "Operations team determines incident severity, "
                "business impact and priority."
            ),
            "role": "Incident Manager",
            "duration_minutes": 20,
        },

        {
            "sequence": 3,
            "step_id": "manual_03",
            "name": "Evidence Collection",
            "enterprise_name": "Evidence & Operational Data Collection",
            "description": (
                "Logs, metrics, deployment history and "
                "configuration information are collected."
            ),
            "role": "SRE Engineer",
            "duration_minutes": 45,
        },

        {
            "sequence": 4,
            "step_id": "manual_04",
            "name": "Log Investigation",
            "enterprise_name": "Application & Infrastructure Log Analysis",
            "description": (
                "Engineers manually inspect application "
                "and infrastructure logs."
            ),
            "role": "Application Support Engineer",
            "duration_minutes": 60,
        },

        {
            "sequence": 5,
            "step_id": "manual_05",
            "name": "Historical Analysis",
            "enterprise_name": "Historical Incident & Knowledge Analysis",
            "description": (
                "Previous incidents, knowledge articles and "
                "known problems are reviewed."
            ),
            "role": "Senior SRE Engineer",
            "duration_minutes": 45,
        },

        {
            "sequence": 6,
            "step_id": "manual_06",
            "name": "Root Cause Investigation",
            "enterprise_name": "Root Cause Determination",
            "description": (
                "Technical teams correlate evidence and "
                "determine the probable root cause."
            ),
            "role": "Senior SRE Engineer",
            "duration_minutes": 90,
        },

        {
            "sequence": 7,
            "step_id": "manual_07",
            "name": "Validation & RCA Report",
            "enterprise_name": "Root Cause Validation & Executive Reporting",
            "description": (
                "Root cause is validated and the final "
                "incident RCA report is prepared."
            ),
            "role": "Incident Manager",
            "duration_minutes": 45,
        },
    ]

    @classmethod
    def get_steps(
        cls,
    ) -> list[dict[str, Any]]:

        return cls.STEPS.copy()

    @classmethod
    def total_minutes(
        cls,
    ) -> int:

        return sum(
            step["duration_minutes"]
            for step in cls.STEPS
        )

    @classmethod
    def total_hours(
        cls,
    ) -> float:

        return (
            cls.total_minutes()
            / 60
        )

    @classmethod
    def total_person_hours(
        cls,
    ) -> float:

        return sum(
            step["duration_minutes"]
            / 60
            for step in cls.STEPS
        )

    @classmethod
    def resource_count(
        cls,
    ) -> int:

        return len(
            set(
                step["role"]
                for step in cls.STEPS
            )
        )

    @classmethod
    def get_resource_roles(
        cls,
    ) -> list[str]:

        return list(
            dict.fromkeys(
                step["role"]
                for step in cls.STEPS
            )
        )