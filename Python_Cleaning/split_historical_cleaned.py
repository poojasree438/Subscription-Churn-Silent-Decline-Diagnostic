from pathlib import Path

folder = Path(
    r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning"
)

source = folder / "user_logs_historical_cleaned.csv"

output = folder / "Split_Files" / "Historical_Cleaned"
output.mkdir(parents=True, exist_ok=True)

part_size = 1024 * 1024 * 1024  # 1 GiB
buffer_size = 8 * 1024 * 1024  # 8 MB

with open(source, "rb") as original:
    part = 1

    while True:
        data = original.read(buffer_size)
        if not data:
            break

        name = output / f"historical_part_{part:03d}.bin"

        with open(name, "wb") as split:
            written = 0

            while data:
                split.write(data)
                written += len(data)

                if written >= part_size:
                    break

                data = original.read(buffer_size)

        print(f"Created: {name.name}")
        part += 1

print("Splitting completed!")