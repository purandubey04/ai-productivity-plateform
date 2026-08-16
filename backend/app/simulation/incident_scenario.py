INCIDENT_SCENARIO = {
    "incident_id": "INC-1042",
    "title": "Payment API latency and timeout",
    "severity": "P1",
    "service": "payment-service",

    "description": (
        "Payment API response time increased significantly "
        "and users started receiving timeout errors."
    ),

    "timeline": [
        {
            "step_id": 1,
            "name": "Incident Detection",
            "manual_minutes": 20,
            "ai_minutes": 2,
            "manual_resources": 1,
            "ai_resources": 1,
            "manual_role": "L1 Support Engineer",
            "ai_role": "AI Incident Agent",
        },

        {
            "step_id": 2,
            "name": "Initial Triage",
            "manual_minutes": 60,
            "ai_minutes": 5,
            "manual_resources": 2,
            "ai_resources": 1,
            "manual_role": "L1 + Application Engineer",
            "ai_role": "AI Incident Agent",
        },

        {
            "step_id": 3,
            "name": "Log Investigation",
            "manual_minutes": 120,
            "ai_minutes": 5,
            "manual_resources": 2,
            "ai_resources": 1,
            "manual_role": "Application Engineers",
            "ai_role": "Evidence Agent",
        },

        {
            "step_id": 4,
            "name": "Metric Analysis",
            "manual_minutes": 90,
            "ai_minutes": 4,
            "manual_resources": 2,
            "ai_resources": 1,
            "manual_role": "Application + DBA",
            "ai_role": "Evidence Agent",
        },

        {
            "step_id": 5,
            "name": "Historical Incident Search",
            "manual_minutes": 90,
            "ai_minutes": 3,
            "manual_resources": 1,
            "ai_resources": 1,
            "manual_role": "Application Engineer",
            "ai_role": "ML Similarity Agent",
        },

        {
            "step_id": 6,
            "name": "Root Cause Analysis",
            "manual_minutes": 120,
            "ai_minutes": 4,
            "manual_resources": 3,
            "ai_resources": 1,
            "manual_role": "Application + DBA + L2",
            "ai_role": "RCA Agent",
        },

        {
            "step_id": 7,
            "name": "RCA Validation",
            "manual_minutes": 60,
            "ai_minutes": 10,
            "manual_resources": 2,
            "ai_resources": 1,
            "manual_role": "Application + DBA",
            "ai_role": "Incident Engineer",
        },

        {
            "step_id": 8,
            "name": "Resolution",
            "manual_minutes": 90,
            "ai_minutes": 20,
            "manual_resources": 3,
            "ai_resources": 2,
            "manual_role": "Application + DBA + L2",
            "ai_role": "Engineer + AI Assistant",
        },

        {
            "step_id": 9,
            "name": "RCA Documentation",
            "manual_minutes": 60,
            "ai_minutes": 5,
            "manual_resources": 1,
            "ai_resources": 1,
            "manual_role": "Incident Manager",
            "ai_role": "AI Documentation Agent",
        },
    ],
}