from pathlib import Path

folder = Path(
    r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning"
)

source = folder / "user_logs_jan_feb_2017.csv"

output = folder / "Split_Files" / "Jan_Feb_2017"
output.mkdir(parents=True, exist_ok=True)

part_size = 1024 * 1024 * 1024  # 1 GB

with open(source, "rb") as original:
    part = 1

    while True:
        data = original.read(part_size)

        if not data:
            break

        destination = output / f"jan_feb_part_{part:03d}.bin"

        with open(destination, "wb") as split:
            split.write(data)

        print(f"Created: {destination.name}")
        part += 1

print("Splitting completed!")