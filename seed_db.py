from __future__ import annotations

from database import seed_samples_from_csv


def main() -> None:
    row_count = seed_samples_from_csv()
    print(f"MySQL database is ready. language_samples table now contains {row_count} rows.")


if __name__ == "__main__":
    main()
