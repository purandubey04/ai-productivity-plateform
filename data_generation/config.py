from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data"
GENERATED_DIR = DATA_DIR / "generated"

INCIDENT_DIR = GENERATED_DIR / "incidents"
LOG_DIR = GENERATED_DIR / "logs"
METRICS_DIR = GENERATED_DIR / "metrics"
DEPLOYMENT_DIR = GENERATED_DIR / "deployments"
GIT_DIR = GENERATED_DIR / "git"
DEPENDENCY_DIR = GENERATED_DIR / "dependencies"
RESOURCE_DIR = GENERATED_DIR / "resources"
TECHNOLOGY_DIR = GENERATED_DIR / "technologies"
HISTORICAL_RCA_DIR = GENERATED_DIR / "historical_rca"

GROUND_TRUTH_DIR = DATA_DIR / "ground_truth"


ALL_DIRECTORIES = [
    DATA_DIR,
    GENERATED_DIR,
    INCIDENT_DIR,
    LOG_DIR,
    METRICS_DIR,
    DEPLOYMENT_DIR,
    GIT_DIR,
    DEPENDENCY_DIR,
    RESOURCE_DIR,
    TECHNOLOGY_DIR,
    HISTORICAL_RCA_DIR,
    GROUND_TRUTH_DIR,
]


def create_directories():
    for directory in ALL_DIRECTORIES:
        directory.mkdir(
            parents=True,
            exist_ok=True,
        )