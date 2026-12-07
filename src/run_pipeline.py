import subprocess
import sys

scripts = [
    "src/clean_data.py",
    "src/create_shipments.py",
    "src/save_kpis.py",
    "src/detect_anomalies.py",
    "src/generate_ai_insights.py",
    "src/generate_report.py"
]

print("\n===================================")
print(" LOGISTICS INTELLIGENCE PIPELINE")
print("===================================\n")

for script in scripts:
    print(f"\nRunning: {script}")

    try:
        subprocess.run(
            [sys.executable, script],
            check=True
        )

        print(f"Completed: {script}")

    except subprocess.CalledProcessError:
        print(f"\nERROR: Pipeline stopped at {script}")
        sys.exit(1)

print("\n===================================")
print(" PIPELINE COMPLETED SUCCESSFULLY!")
print(" HTML report: reports/logistics_performance_report.html")
print("===================================")