PRODUCTIVITY_CONFIG = {
    "currency": "INR",

    "manual": {
        "resources": [
            {
                "role": "L1 Support Engineer",
                "count": 1,
                "hourly_cost": 1000,
            },
            {
                "role": "Application Engineer",
                "count": 1,
                "hourly_cost": 1800,
            },
            {
                "role": "Database Engineer",
                "count": 1,
                "hourly_cost": 2200,
            },
        ],

        "steps": [
            {
                "name": "Incident triage",
                "hours": 1.0,
            },
            {
                "name": "Log investigation",
                "hours": 2.0,
            },
            {
                "name": "Metric analysis",
                "hours": 1.5,
            },
            {
                "name": "Application investigation",
                "hours": 1.5,
            },
            {
                "name": "Database investigation",
                "hours": 1.5,
            },
            {
                "name": "Root cause validation",
                "hours": 1.0,
            },
            {
                "name": "RCA documentation",
                "hours": 1.0,
            },
        ],
    },

    "ai": {
        "resources": [
            {
                "role": "Incident Engineer",
                "count": 1,
                "hourly_cost": 1800,
            },
        ],

        "steps": [
            {
                "name": "Incident ingestion",
                "minutes": 2,
            },
            {
                "name": "Evidence collection",
                "minutes": 5,
            },
            {
                "name": "Historical similarity search",
                "minutes": 3,
            },
            {
                "name": "RCA generation",
                "minutes": 4,
            },
            {
                "name": "Human validation",
                "minutes": 10,
            },
            {
                "name": "RCA documentation",
                "minutes": 5,
            },
        ],
    },
}