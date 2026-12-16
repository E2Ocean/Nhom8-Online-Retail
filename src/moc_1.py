"""Chạy bằng lệnh python -m src.moc_1 từ thư mục gốc của dự án."""

import argparse
import json
import sys
from pathlib import Path
from xml.etree.ElementTree import ParseError
from zipfile import BadZipFile

from openpyxl.utils.exceptions import InvalidFileException

from src.dataset import DEFAULT_WORKBOOK, ROOT, download_workbook, inspect_workbook

DEFAULT_REPORT = ROOT / "data" / "checks" / "kiem_tra_du_lieu.json"


def main() -> int:
    parser = argparse.ArgumentParser(description="Tải và kiểm tra Online Retail II.")
    parser.add_argument("--file", type=Path, default=DEFAULT_WORKBOOK, help="Đường dẫn XLSX.")
    parser.add_argument("--download", action="store_true", help="Tải UCI nếu chưa có XLSX.")
    parser.add_argument("--output", type=Path, default=DEFAULT_REPORT, help="File JSON kết quả.")
    args = parser.parse_args()

    if args.file.suffix.lower() != ".xlsx" or args.output.suffix.lower() != ".json":
        parser.error("--file cần có đuôi .xlsx và --output cần có đuôi .json.")
    if args.file.resolve() == args.output.resolve():
        parser.error("File dữ liệu và file kết quả phải nằm ở hai đường dẫn khác nhau.")

    try:
        if args.download:
            print("Đang kiểm tra file cục bộ hoặc tải từ UCI...", flush=True)
            downloaded = download_workbook(args.file)
            print("Đã tải workbook." if downloaded else "Đang dùng workbook đã có.")

        if not args.file.is_file():
            raise FileNotFoundError(f"Chưa có file {args.file}. Chạy thêm --download hoặc tải từ trang UCI.")

        print("Đang đọc hai sheet. File lớn nên có thể mất vài phút...", flush=True)
        report = inspect_workbook(args.file)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                               encoding="utf-8")
    except (OSError, BadZipFile, InvalidFileException, ParseError, ValueError) as error:
        print(f"Lỗi kiểm tra dữ liệu: {error}", file=sys.stderr)
        return 1

    for sheet in report["sheets"]:
        rows = f"{sheet['rows']:,}"
        print(f"{sheet['name']}: {rows} dòng ({sheet['first_date']} đến {sheet['last_date']})")
    print(f"Tổng dòng: {report['total_rows']:,}")
    print(f"SHA-256: {report['sha256']}")
    print(f"Đã lưu báo cáo: {args.output}")

    if not report["row_count_matches_uci"]:
        print("Số dòng khác mốc UCI. Kiểm tra lại phiên bản workbook trước khi nộp.",
              file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
