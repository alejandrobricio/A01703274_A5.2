"""
computeSales.py

Compute total cost of sales using a product price catalogue.

Usage:
    python computeSales.py priceCatalogue.json salesRecord.json

Requirements:
- Invoked from command line receiving two JSON files as parameters.
- Print results to screen and to a file named SalesResults.txt.
- Handle invalid data: display errors and continue execution.
- Show elapsed execution time.
- Be compliant with PEP 8.
"""

from __future__ import annotations

import json
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple


DEFAULT_RESULTS_FILENAME = "SalesResults.txt"


@dataclass(frozen=True)
class SaleItem:
    """Represents one sale item (product name and quantity)."""
    product: str
    quantity: float


def eprint(message: str) -> None:
    """Print messages to stderr."""
    print(message, file=sys.stderr)


def load_json(path: Path) -> Any:
    """Load JSON file content."""
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def build_catalogue(raw: Any) -> Dict[str, float]:
    """
    Build {title: price} from the catalogue JSON.

    Confirmed catalogue format:
    - list of dicts containing 'title' and 'price'
    """
    catalogue: Dict[str, float] = {}

    if not isinstance(raw, list):
        eprint("[ERROR] Catalogue JSON must be a list of product objects.")
        return catalogue

    for idx, entry in enumerate(raw, start=1):
        if not isinstance(entry, dict):
            eprint(f"[WARN] Catalogue entry #{idx} is not an object. Skipped.")
            continue

        title = entry.get("title")
        price = entry.get("price")

        if not isinstance(title, str) or not title.strip():
            eprint(f"[WARN] Catalogue entry #{idx} has invalid title. Skipped.")
            continue

        try:
            price_value = float(price)
        except (TypeError, ValueError):
            eprint(f"[WARN] Catalogue entry #{idx} has invalid price. Skipped.")
            continue

        catalogue[title.strip()] = price_value

    return catalogue


def _get_ci(dct: Dict[str, Any], keys: Iterable[str]) -> Any:
    """Get dict value by key, case-insensitive, trying multiple key names."""
    lower_map = {str(k).lower(): v for k, v in dct.items()}
    for key in keys:
        value = lower_map.get(key.lower())
        if value is not None:
            return value
    return None


def _extract_sales_list(raw: Any) -> Optional[List[Any]]:
    """
    Try to find the list of sales items inside the sales JSON.
    Supports shapes:
    - list [...]
    - dict with list inside keys: sales/items/records/data
    - dict with nested dict holding list
    """
    if isinstance(raw, list):
        return raw

    if isinstance(raw, dict):
        # Direct list inside dict
        for key in ("sales", "items", "records", "data"):
            value = raw.get(key)
            if isinstance(value, list):
                return value

        # Nested list case
        for outer_key in ("sales", "data", "payload", "result"):
            outer_val = raw.get(outer_key)
            if isinstance(outer_val, dict):
                for inner_key in ("items", "records", "sales", "data"):
                    inner_val = outer_val.get(inner_key)
                    if isinstance(inner_val, list):
                        return inner_val

    return None


def parse_sales(raw: Any) -> List[SaleItem]:
    """
    Parse sales items into a list of SaleItem.

    Supports:
    - dict entries with case-insensitive keys:
        product/title/name and quantity/qty/count
    - product may itself be a dict with title/name
    - list entries as pairs: ["Product", 2]
    """
    sales_list = _extract_sales_list(raw)
    if sales_list is None:
        eprint("[ERROR] Sales JSON does not contain a list of sales items.")
        return []

    parsed: List[SaleItem] = []

    for idx, entry in enumerate(sales_list, start=1):
        product: Any = None
        quantity: Any = None

        if isinstance(entry, dict):
            product = _get_ci(entry, ("product", "title", "name"))
            quantity = _get_ci(entry, ("quantity", "qty", "count"))
        elif isinstance(entry, (list, tuple)) and len(entry) >= 2:
            product, quantity = entry[0], entry[1]
        else:
            eprint(f"[WARN] Sales item #{idx} has invalid structure. Skipped.")
            continue

        # If product is an object like {"title": "..."} take its title/name/product
        if isinstance(product, dict):
            product = _get_ci(product, ("title", "name", "product"))

        if not isinstance(product, str) or not product.strip():
            eprint(f"[WARN] Sales item #{idx} has invalid product. Skipped.")
            continue

        try:
            qty_value = float(quantity)
        except (TypeError, ValueError):
            eprint(f"[WARN] Sales item #{idx} has invalid quantity. Skipped.")
            continue

        if qty_value <= 0:
            eprint(f"[WARN] Sales item #{idx} has non-positive quantity. Skipped.")
            continue

        parsed.append(SaleItem(product=product.strip(), quantity=qty_value))

    return parsed


def compute_total(
    catalogue: Dict[str, float],
    sales: Iterable[SaleItem],
) -> Tuple[float, int, int]:
    """
    Compute total cost, returning (total, processed, skipped_not_found).
    """
    total = 0.0
    processed = 0
    skipped = 0

    for item in sales:
        price = catalogue.get(item.product)
        if price is None:
            skipped += 1
            eprint(f"[WARN] Product not found in catalogue: '{item.product}'")
            continue

        total += price * item.quantity
        processed += 1

    return total, processed, skipped


def format_report(
    total: float,
    processed: int,
    skipped: int,
    elapsed: float,
) -> str:
    """Create a human-readable report."""
    return (
        "Sales Computation Results\n"
        "-------------------------\n"
        f"Processed items: {processed}\n"
        f"Skipped (not found): {skipped}\n"
        f"TOTAL COST: {total:.2f}\n"
        f"Elapsed time (s): {elapsed:.6f}\n"
    )


def write_report(path: Path, report: str) -> None:
    """Write report text to a file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report, encoding="utf-8")


def run_sales_computation(catalogue_path: Path, sales_path: Path) -> str:
    """Load inputs, compute total, and return the formatted report."""

    raw_catalogue = load_json(catalogue_path)
    raw_sales = load_json(sales_path)

    catalogue = build_catalogue(raw_catalogue)
    if not catalogue:
        eprint("[WARN] Catalogue is empty after parsing.")

    sales_items = parse_sales(raw_sales)
    if not sales_items:
        eprint("[WARN] Sales record is empty after parsing.")

    total, processed, skipped = compute_total(catalogue, sales_items)
    elapsed = 0.0  # will be replaced by main timing
    return format_report(total, processed, skipped, elapsed)


def main(argv: List[str]) -> int:
    """Program entry point. Returns process exit code."""
    start = time.perf_counter()

    if len(argv) != 3:
        eprint("Usage: python compute_sales.py priceCatalogue.json salesRecord.json")
        return 1

    catalogue_path = Path(argv[1])
    sales_path = Path(argv[2])

    try:
        report = run_sales_computation(catalogue_path, sales_path)
    except (OSError, json.JSONDecodeError) as exc:
        eprint(
            f"[ERROR] Cannot process input files: {exc}"
        )

        return 1

    elapsed = time.perf_counter() - start
    report = report.replace(
        "Elapsed time (s): 0.000000",
        f"Elapsed time (s): {elapsed:.6f}"
    )

    print(report)

    results_dir = Path(__file__).resolve().parent.parent / "results"
    results_file = results_dir / DEFAULT_RESULTS_FILENAME
    write_report(results_file, report)

    print(f"Results file written to: {results_file.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
