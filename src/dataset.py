"""Tải workbook UCI và kiểm tra cấu trúc dữ liệu gốc."""

from contextlib import closing
from datetime import date, datetime
from hashlib import sha256
from pathlib import Path
from shutil import copyfileobj
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from zipfile import ZipFile

from openpyxl import load_workbook

DATASET_URL = "https://archive.ics.uci.edu/dataset/502/online+retail+ii"
DOWNLOAD_URL = "https://archive.ics.uci.edu/static/public/502/online%2Bretail%2Bii.zip"
WORKBOOK_NAME = "online_retail_II.xlsx"
ROOT = Path(__file__).resolve().parents[1]
DEFAULT_WORKBOOK = ROOT / "data" / "raw" / WORKBOOK_NAME
SHEETS = ("Year 2009-2010", "Year 2010-2011")
COLUMNS = (
    "Invoice", "StockCode", "Description", "Quantity",
    "InvoiceDate", "Price", "Customer ID", "Country",
)
REFERENCE_ROW_COUNT = 1_067_371


def download_workbook(destination: Path) -> bool:
    """Trả về True khi tải mới. File sẵn có được giữ để kiểm tra lại."""
    if destination.is_file():
        return False

    destination.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=destination.parent) as temporary_dir:
        archive = Path(temporary_dir) / "uci.zip"
        workbook_path = Path(temporary_dir) / WORKBOOK_NAME

        with urlopen(DOWNLOAD_URL, timeout=60) as response, archive.open("wb") as output:
            copyfileobj(response, output)

        # Chỉ đọc workbook dự kiến từ ZIP, không giải nén toàn bộ.
        with ZipFile(archive) as source:
            members = [
                member for member in source.infolist()
                if not member.is_dir() and Path(member.filename).name == WORKBOOK_NAME
            ]
            if len(members) != 1:
                raise ValueError(f"Gói UCI phải có đúng một file {WORKBOOK_NAME}.")
            with source.open(members[0]) as input_file, workbook_path.open("wb") as output:
                copyfileobj(input_file, output)

        with closing(load_workbook(workbook_path, read_only=True)) as workbook:
            for sheet_name in SHEETS:
                column_rows(workbook, sheet_name)

        workbook_path.replace(destination)

    return True


def column_rows(workbook, sheet_name):
    """Kiểm tra header và trả iterator tới các dòng dữ liệu còn lại."""
    if sheet_name not in workbook.sheetnames:
        raise ValueError(f"Thiếu sheet {sheet_name}. Các sheet có sẵn: {workbook.sheetnames}")

    rows = workbook[sheet_name].iter_rows(values_only=True)
    columns = tuple(value.strip() if isinstance(value, str) else value
                    for value in next(rows, ()))
    if columns != COLUMNS:
        raise ValueError(f"Sheet {sheet_name} có header khác dữ liệu ML04: {columns!r}")
    return rows


def inspect_sheet(workbook, sheet_name):
    """Đếm bản ghi và thống kê kiểm tra tối thiểu mà không nạp cả sheet vào RAM."""
    row_count = 0
    invalid_dates = 0
    earliest = None
    latest = None
    missing = dict.fromkeys(COLUMNS, 0)
    for row in column_rows(workbook, sheet_name):
        if all(value is None for value in row):
            continue

        row_count += 1
        for column, value in zip(COLUMNS, row):
            if value is None or (isinstance(value, str) and not value.strip()):
                missing[column] += 1

        timestamp = row[4]
        if not isinstance(timestamp, (date, datetime)):
            invalid_dates += 1
            continue

        day = timestamp.date() if isinstance(timestamp, datetime) else timestamp
        earliest = day if earliest is None else min(earliest, day)
        latest = day if latest is None else max(latest, day)

    if row_count == 0:
        raise ValueError(f"Sheet {sheet_name} không có bản ghi.")

    return {
        "name": sheet_name,
        "rows": row_count,
        "first_date": earliest.isoformat() if earliest else None,
        "last_date": latest.isoformat() if latest else None,
        "missing": missing,
        "blank_or_invalid_invoice_dates": invalid_dates,
    }


def file_sha256(path: Path) -> str:
    digest = sha256()
    with path.open("rb") as input_file:
        for chunk in iter(lambda: input_file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inspect_workbook(path: Path) -> dict:
    """Đọc cả hai sheet và trả số liệu gốc phục vụ đề xuất Mốc 1."""
    with closing(load_workbook(path, read_only=True)) as workbook:
        sheets = [inspect_sheet(workbook, sheet_name) for sheet_name in SHEETS]

    total_rows = sum(sheet["rows"] for sheet in sheets)
    return {
        "dataset": "Online Retail II",
        "uci_id": 502,
        "source": DATASET_URL,
        "license": "CC BY 4.0",
        "doi": "10.24432/C5CG6D",
        "file": path.name,
        "bytes": path.stat().st_size,
        "sha256": file_sha256(path),
        "columns": list(COLUMNS),
        "sheets": sheets,
        "total_rows": total_rows,
        "uci_reference_rows": REFERENCE_ROW_COUNT,
        "row_count_matches_uci": total_rows == REFERENCE_ROW_COUNT,
    }
