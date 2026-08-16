from typing import List, Dict


RESOURCE_CONFIG: List[Dict] = [
    {
        "role": "L1 Support Engineer",
        "hourly_rate": 1000,
    },
    {
        "role": "Application Engineer",
        "hourly_rate": 1800,
    },
    {
        "role": "Database Engineer",
        "hourly_rate": 2200,
    },
    {
        "role": "L2 Support Engineer",
        "hourly_rate": 2000,
    },
    {
        "role": "Incident Manager",
        "hourly_rate": 2500,
    },
]


class ResourceModel:

    def get_rate(self, role: str) -> float:

        for resource in RESOURCE_CONFIG:

            if resource["role"] == role:
                return resource["hourly_rate"]

        return 1500.0