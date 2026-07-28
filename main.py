import subprocess
import sys

try:
    subprocess.run([sys.executable, "scripts/initial_eda.py"], check=True)
    subprocess.run([sys.executable, "scripts/data_cleaning.py"], check=True)
    subprocess.run([sys.executable, "scripts/load_to_sqlite.py"], check=True)
    subprocess.run([sys.executable, "scripts/kpi_calculation.py"], check=True)

    print("EXECUTION COMPLETED SUCCESSFULLY")

except Exception as e:
    print("Failed!")
    print(e)