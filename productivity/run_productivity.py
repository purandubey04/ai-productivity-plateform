import json

from productivity.productivity_engine import (
    calculate_productivity,
)


MANUAL_FILE = (
    "data/generated/manual_rca_results.json"
)

AI_FILE = (
    "data/generated/ai_rca_results.json"
)

OUTPUT_FILE = (
    "data/generated/productivity_results.json"
)


def load_json(path):

    with open(
        path,
        "r",
        encoding="utf-8",
    ) as file:

        return json.load(file)


def main():

    print()
    print(
        "========================================"
    )
    print(
        " PRODUCTIVITY MEASUREMENT ENGINE"
    )
    print(
        "========================================"
    )

    manual_results = load_json(
        MANUAL_FILE
    )

    ai_results = load_json(
        AI_FILE
    )

    result = calculate_productivity(
        manual_results,
        ai_results,
    )

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            result,
            file,
            indent=2,
        )

    summary = result["summary"]

    print()

    print(
        f"Incidents analyzed: "
        f"{summary['incidents_analyzed']}"
    )

    print()

    print(
        f"Manual RCA time: "
        f"{summary['average_manual_time_minutes']:.2f} min"
    )

    print(
        f"AI RCA time: "
        f"{summary['average_ai_time_minutes']:.2f} min"
    )

    print(
        f"Time saved: "
        f"{summary['average_time_saved_minutes']:.2f} min"
    )

    print(
        f"Time reduction: "
        f"{summary['average_time_saved_percent']:.2f}%"
    )

    print()

    print(
        f"Manual cost: "
        f"${summary['average_manual_cost']:.2f}"
    )

    print(
        f"AI cost: "
        f"${summary['average_ai_cost']:.4f}"
    )

    print(
        f"Cost saved: "
        f"${summary['average_cost_saved']:.2f}"
    )

    print(
        f"Cost reduction: "
        f"{summary['average_cost_saved_percent']:.2f}%"
    )

    print()

    print(
        f"Capacity released: "
        f"{summary['capacity_released_hours']:.2f} hours"
    )

    print()

    print(
        "Annual ROI:"
    )

    print(
        f"  Annual manual cost: "
        f"${summary['annual_roi']['annual_manual_cost']:,.2f}"
    )

    print(
        f"  Total AI cost: "
        f"${summary['annual_roi']['total_ai_cost']:,.2f}"
    )

    print(
        f"  Annual savings: "
        f"${summary['annual_roi']['annual_savings']:,.2f}"
    )

    print(
        f"  ROI: "
        f"{summary['annual_roi']['roi_percent']:.2f}%"
    )

    print()

    print(
        f"Output: {OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()