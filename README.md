# ML04 – Phân khúc khách hàng bán lẻ trực tuyến

Mốc 1 của học phần Học máy. Dự án dùng lịch sử mua hàng để phân khúc khách hàng, sau đó kiểm chứng các phân khúc bằng hành vi trong 90 ngày tiếp theo.

- [File PDF ML04-Online-Retail](reports/ML04_Moc_1.pdf)
- [Hướng dẫn tải dữ liệu](data/dulieu.md)
- [Từ điển dữ liệu](data/tu_dien_du_lieu.md)
- [Dữ liệu thu thập](data/colab.txt)
- [Kết quả kiểm tra workbook UCI](reports/kiem_tra_du_lieu.json)
- [Code chạy dự án mốc 1](src/...py)

## Chạy kiểm tra dữ liệu

Yêu cầu Python 3.10 trở lên. Các lệnh chạy trong thư mục có `README.md` và `requirements.txt`.

**Windows (PowerShell)**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.moc_1 --download
```

Nếu máy chỉ có lệnh `python`, dùng `python -m venv .venv` cho dòng đầu.

**macOS hoặc Linux**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m src.moc_1 --download
```

Lệnh tải workbook về `data/raw/online_retail_II.xlsx` khi chưa có file, kiểm tra tám cột và quét hai sheet. Kết quả JSON lưu tại `data/checks/kiem_tra_du_lieu.json`. Quá trình quét Excel có thể mất vài phút. Chạy lại cùng lệnh sẽ dùng file đã có.

Nếu chọn tải thủ công từ trang UCI, giải nén ZIP và đặt workbook vào `data/raw/`, sau đó bỏ `--download`. Có thể kiểm tra workbook ở vị trí khác bằng `--file "đường_dẫn_tới_file.xlsx"`. Khi mã thoát là 2, file JSON vẫn được sinh để đối chiếu, nhưng tổng số dòng khác số UCI công bố.

## Nguồn và phiên bản

Chen, D. (2012). *Online Retail II*. UCI Machine Learning Repository, ID 502. [Trang dữ liệu UCI](https://archive.ics.uci.edu/dataset/502/online+retail+ii), [DOI 10.24432/C5CG6D](https://doi.org/10.24432/C5CG6D), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

File nguồn `online_retail_II.xlsx` gồm hai sheet `Year 2009-2010` và `Year 2010-2011`. Bản JSON trong `reports/` ghi kích thước, SHA-256, số dòng, thời gian và số ô thiếu khi kiểm tra dữ liệu gốc. Dữ liệu Excel được lưu riêng trên máy và tải lại từ UCI khi cần.

## Phạm vi Mốc 1

Gói này gồm phát biểu bài toán, kế hoạch kiểm chứng, mã tải và kiểm tra dữ liệu, từ điển dữ liệu và phân công. Các kết quả phân khúc, độ ổn định, hành vi mua lại và dashboard thuộc các mốc tiếp theo.

## Cấu trúc kho

| Đường dẫn | Nội dung |
|---|---|
| `README.md`, `requirements.txt` | Hướng dẫn chạy và phiên bản thư viện |
| `data/` | Hướng dẫn tải và từ điển dữ liệu |
| `src/` | Mã tải, đọc và kiểm tra workbook ở Mốc 1 |
| `reports/` | File PDF gồm kết quả kiểm tra dữ liệu, tài liệu bàn giao và phân công công việc |