import csv
import math
import os
from typing import Any, Dict, List


def get_csv_summary(filepath: str, population_std: bool = False) -> Dict[str, Dict[str, float]]:
    """
    Read a CSV file and calculate summary statistics for all fully numeric columns.

    Args:
        filepath: Path to the CSV file.
        population_std: Controls how standard deviation is computed.
                        If True, divides variance by n (population std dev).
                        If False, divides variance by n-1 (sample std dev);
                        returns 0.0 when fewer than 2 values are present.

    Returns:
        A dictionary mapping numeric column names to:
        count, mean, median, min, max, std_dev.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the CSV is empty or contains no data rows.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"The file '{filepath}' was not found.")

    with open(filepath, mode="r", encoding="utf-8", newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        fieldnames = reader.fieldnames

        if not fieldnames:
            raise ValueError("The CSV file is empty or has no header row.")

        column_data: Dict[str, List[float]] = {name: [] for name in fieldnames}
        non_empty_counts: Dict[str, int] = {name: 0 for name in fieldnames}
        invalid_numeric_columns = set()
        has_data = False

        for row in reader:
            has_data = True
            for column_name in fieldnames:
                raw_value = row.get(column_name, "")
                value_stripped = raw_value.strip() if raw_value is not None else ""

                if value_stripped == "":
                    continue

                non_empty_counts[column_name] += 1

                try:
                    column_data[column_name].append(float(value_stripped))
                except ValueError:
                    invalid_numeric_columns.add(column_name)

        if not has_data:
            raise ValueError("The CSV file contains no data rows.")

    summary: Dict[str, Dict[str, float]] = {}

    for column_name in fieldnames:
        if column_name in invalid_numeric_columns:
            continue

        numeric_values = column_data[column_name]
        if not numeric_values or len(numeric_values) != non_empty_counts[column_name]:
            continue

        sorted_numeric_values = sorted(numeric_values)
        count_values = len(sorted_numeric_values)
        mean_value = sum(sorted_numeric_values) / count_values

        if count_values % 2 == 1:
            median_value = sorted_numeric_values[count_values // 2]
        else:
            median_value = (sorted_numeric_values[count_values // 2 - 1] + sorted_numeric_values[count_values // 2]) / 2

        variance_sum = sum((element - mean_value) ** 2 for element in sorted_numeric_values)

        if population_std:
            standard_deviation = math.sqrt(variance_sum / count_values)
        else:
            standard_deviation = math.sqrt(variance_sum / (count_values - 1)) if count_values > 1 else 0.0

        summary[column_name] = {
            "count": float(count_values),
            "mean": round(mean_value, 2),
            "median": round(median_value, 2),
            "min": float(sorted_numeric_values[0]),
            "max": float(sorted_numeric_values[-1]),
            "std_dev": round(standard_deviation, 2),
        }

    return summary


def main() -> None:
    filename = "sample_sales.csv"

    if not os.path.exists(filename):
        with open(filename, "w", encoding="utf-8", newline="") as file_handle:
            writer = csv.writer(file_handle)
            writer.writerow(["Region", "Units", "Revenue", "Cost"])
            writer.writerow(["North", "10", "100.50", "50.00"])
            writer.writerow(["South", "15", "150.75", "75.25"])
            writer.writerow(["East", "8", "80.00", "40.10"])
            writer.writerow(["West", "20", "210.00", "105.00"])

    try:
        csv_summary_results = get_csv_summary(filename)

        print(f"Summary for {filename}:")
        print("-" * 60)
        for column_name, statistics in csv_summary_results.items():
            print(f"Column: {column_name}")
            for statistic_name, statistic_value in statistics.items():
                print(f"  {statistic_name:8}: {statistic_value}")
            print("-" * 60)

    except Exception as error:
        print(f"Error: {error}")

   

if __name__ == "__main__":
    main()