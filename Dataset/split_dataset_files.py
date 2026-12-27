
from pathlib import Path

CHUNK_SIZE = 1024 * 1024 * 1024  # 1 GB

files_to_split = [
    (
        Path("Dataset/user_logs.csv/user_logs.csv"),
        Path("Dataset/Split_Files/User_Logs")
    ),
    (
        Path("Dataset/user_logs_v2.csv/data/churn_comp_refresh/user_logs_v2.csv"),
        Path("Dataset/Split_Files/User_Logs_V2")
    )
]

for source, output_folder in files_to_split:
    if not source.exists():
        print(f"FILE NOT FOUND: {source}")
        continue

    output_folder.mkdir(parents=True, exist_ok=True)

    print(f"\nSplitting: {source}")
    part_number = 1

    with source.open("rb") as input_file:
        while True:
            chunk = input_file.read(CHUNK_SIZE)

            if not chunk:
                break

            output_file = output_folder / f"part_{part_number:03d}.bin"

            with output_file.open("wb") as part_file:
                part_file.write(chunk)

            print(f"Created: {output_file}")
            part_number += 1

    print(f"Completed: {source}")
