from data_generation.config import (
    create_directories,
)

from data_generation.seed import (
    initialize_seed,
)

from data_generation.incident_generator import (
    generate_incidents,
)

from data_generation.log_generator import (
    generate_logs,
)

from data_generation.metrics_generator import (
    generate_metrics,
)

from data_generation.deployment_generator import (
    generate_deployments,
)

from data_generation.git_generator import (
    generate_git_changes,
)

from data_generation.dependency_generator import (
    generate_dependencies,
)

from data_generation.resource_generator import (
    generate_resources,
)

from data_generation.technology_generator import (
    generate_technologies,
)

from data_generation.ground_truth_generator import (
    generate_ground_truth,
)


def main():

    print(
        "\n===================================="
    )
    print(
        " AI PRODUCTIVITY MOCK DATA GENERATOR"
    )
    print(
        "====================================\n"
    )

    initialize_seed()

    print("[1/10] Creating directories...")
    create_directories()

    print("[2/10] Generating incidents...")
    incidents = generate_incidents(100)

    print("[3/10] Generating logs...")
    generate_logs(incidents)

    print("[4/10] Generating metrics...")
    generate_metrics(incidents)

    print("[5/10] Generating deployments...")
    generate_deployments(incidents)

    print("[6/10] Generating Git changes...")
    generate_git_changes(incidents)

    print("[7/10] Generating dependencies...")
    generate_dependencies(incidents)

    print("[8/10] Generating resources...")
    generate_resources(incidents)

    print("[9/10] Generating technologies...")
    generate_technologies(incidents)

    print("[10/10] Generating ground truth...")
    generate_ground_truth(incidents)

    print(
        "\n===================================="
    )
    print(
        " MOCK DATA GENERATION COMPLETED"
    )
    print(
        "===================================="
    )

    print(
        "\nGenerated incidents:",
        len(incidents),
    )

    print(
        "\nData location:"
        "\n  data/generated/"
        "\n  data/ground_truth/"
    )


if __name__ == "__main__":
    main()