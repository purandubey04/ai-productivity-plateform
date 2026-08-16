import json

from ai_rca.orchestrator import (
    run_ai_rca,
)


INCIDENT_FILE = (
    "data/generated/incidents/incidents.json"
)

LOG_FILE = (
    "data/generated/logs/logs.json"
)

METRICS_FILE = (
    "data/generated/metrics/metrics.json"
)

DEPLOYMENT_FILE = (
    "data/generated/deployments/deployments.json"
)

GIT_FILE = (
    "data/generated/git/git_changes.json"
)

DEPENDENCY_FILE = (
    "data/generated/dependencies/dependencies.json"
)

GROUND_TRUTH_FILE = (
    "data/ground_truth/ground_truth.json"
)

OUTPUT_FILE = (
    "data/generated/ai_rca_results.json"
)


def load_json(path):

    with open(
        path,
        "r",
        encoding="utf-8",
    ) as file:

        return json.load(file)


def main():

    incidents = load_json(
        INCIDENT_FILE
    )

    logs = load_json(
        LOG_FILE
    )

    metrics = load_json(
        METRICS_FILE
    )

    deployments = load_json(
        DEPLOYMENT_FILE
    )

    git_changes = load_json(
        GIT_FILE
    )

    dependencies = load_json(
        DEPENDENCY_FILE
    )

    ground_truth = load_json(
        GROUND_TRUTH_FILE
    )

    truth_map = {
        item["incident_number"]: item
        for item in ground_truth
    }

    results = []

    for incident in incidents:

        incident_number = (
            incident["incident_number"]
        )

        truth = truth_map.get(
            incident_number
        )

        if not truth:
            continue

        result = run_ai_rca(

            incident,

            logs,

            metrics,

            deployments,

            git_changes,

            dependencies,

            truth,
        )

        results.append(result)

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            results,
            file,
            indent=2,
        )

    print()
    print(
        "===================================="
    )
    print(
        " AI RCA SIMULATION COMPLETED"
    )
    print(
        "===================================="
    )

    print(
        f"\nIncidents processed: "
        f"{len(results)}"
    )

    if results:

        avg_time = sum(
            r["total_time_minutes"]
            for r in results
        ) / len(results)

        avg_cost = sum(
            r["total_cost"]
            for r in results
        ) / len(results)

        avg_confidence = sum(
            r["confidence"]
            for r in results
        ) / len(results)

        print(
            f"Average AI RCA time: "
            f"{avg_time:.2f} minutes"
        )

        print(
            f"Average AI RCA cost: "
            f"${avg_cost:.4f}"
        )

        print(
            f"Average confidence: "
            f"{avg_confidence:.2%}"
        )

    print(
        f"\nOutput: {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()