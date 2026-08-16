HISTORICAL_INCIDENTS = [
    {
        "incident_id": "INC-0901",
        "title": "Payment API timeout",
        "description": (
            "Payment requests experienced high latency and timeout "
            "errors. Database connection pool utilization reached "
            "critical levels after a deployment."
        ),
        "root_cause": "database_connection_pool_exhaustion",
        "severity": "P1",
    },
    {
        "incident_id": "INC-0902",
        "title": "Checkout API slow response",
        "description": (
            "Checkout API response time increased significantly. "
            "Database connections were exhausted and requests "
            "started timing out."
        ),
        "root_cause": "database_connection_pool_exhaustion",
        "severity": "P1",
    },
    {
        "incident_id": "INC-0903",
        "title": "Payment service database timeout",
        "description": (
            "Payment service generated database timeout errors. "
            "Connection pool utilization was above 95 percent."
        ),
        "root_cause": "database_connection_pool_exhaustion",
        "severity": "P2",
    },
    {
        "incident_id": "INC-0904",
        "title": "Order service 500 errors",
        "description": (
            "Order service generated a large number of HTTP 500 "
            "errors following an application deployment."
        ),
        "root_cause": "application_failure",
        "severity": "P1",
    },
    {
        "incident_id": "INC-0905",
        "title": "Order API application crash",
        "description": (
            "Application instances crashed repeatedly after a new "
            "application version was deployed."
        ),
        "root_cause": "application_failure",
        "severity": "P1",
    },
    {
        "incident_id": "INC-0906",
        "title": "Service CPU saturation",
        "description": (
            "Application response time increased because CPU usage "
            "remained above 95 percent across multiple instances."
        ),
        "root_cause": "infrastructure_capacity",
        "severity": "P2",
    },
    {
        "incident_id": "INC-0907",
        "title": "Application resource exhaustion",
        "description": (
            "Service became slow because infrastructure resources "
            "were exhausted during a traffic spike."
        ),
        "root_cause": "infrastructure_capacity",
        "severity": "P1",
    },
    {
        "incident_id": "INC-0908",
        "title": "Database connection timeout",
        "description": (
            "Database connections were unavailable and API requests "
            "started timing out."
        ),
        "root_cause": "database_connection_pool_exhaustion",
        "severity": "P2",
    },
    {
        "incident_id": "INC-0909",
        "title": "API latency after release",
        "description": (
            "API latency increased immediately after a deployment "
            "and several requests returned errors."
        ),
        "root_cause": "application_failure",
        "severity": "P2",
    },
    {
        "incident_id": "INC-0910",
        "title": "High CPU production incident",
        "description": (
            "Production services experienced high CPU utilization "
            "and degraded response times."
        ),
        "root_cause": "infrastructure_capacity",
        "severity": "P2",
    },
]