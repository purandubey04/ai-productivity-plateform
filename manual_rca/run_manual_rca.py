import json

from manual_rca.manual_rca_engine import (
    run_manual_rca,
)


INCIDENT_FILE = (
    "data/generated/incidents/incidents.json"
)

GROUND_TRUTH_FILE = (
    "data/ground_truth/ground_truth.json"
)

OUTPUT_FILE = (
    "data/generated/manual_rca_results.json"
)


def load_json(file_path):

    with open(
        file_path,
        "r",
        encoding="utf-8",
    ) as file:

        return json.load(file)


def main():

    incidents = load_json(
        INCIDENT_FILE
    )

    ground_truth = load_json(
        GROUND_TRUTH_FILE
    )

    ground_truth_map = {
        item["incident_number"]: item
        for item in ground_truth
    }

    results = []

    for incident in incidents:

        truth = ground_truth_map.get(
            incident["incident_number"]
        )

        if not truth:
            continue

        result = run_manual_rca(
            incident,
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

    print(
        "\n===================================="
    )

    print(
        " MANUAL RCA SIMULATION COMPLETED"
    )

    print(
        "===================================="
    )

    print(
        f"\nIncidents processed: "
        f"{len(results)}"
    )

    if results:

        average_time = (
            sum(
                r["total_time_minutes"]
                for r in results
            )
            / len(results)
        )

        average_cost = (
            sum(
                r["total_cost"]
                for r in results
            )
            / len(results)
        )

        print(
            f"Average investigation time: "
            f"{average_time:.2f} minutes"
        )

        print(
            f"Average investigation cost: "
            f"${average_cost:.2f}"
        )

    print(
        f"\nOutput: {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()