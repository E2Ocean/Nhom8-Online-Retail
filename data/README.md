# Dữ liệu Online Retail II

Dự án ML04 dùng workbook `online_retail_II.xlsx` của Daqing Chen, UCI ID 502, theo giấy phép CC BY 4.0. Mã kiểm tra đọc cả hai sheet `Year 2009-2010` và `Year 2010-2011`.

- [Trang dữ liệu UCI](https://archive.ics.uci.edu/dataset/502/online+retail+ii)
- [DOI 10.24432/C5CG6D](https://doi.org/10.24432/C5CG6D)
- [Từ điển dữ liệu](tu_dien_du_lieu.md)
- [Bản kiểm tra workbook gốc](../models/kiem_tra_du_lieu_uci.json)

## Tải tự động

Cài môi trường theo [README của dự án](../README.md#chạy-kiểm-tra-dữ-liệu). Từ thư mục gốc của repo, chạy lệnh sau với Python trong môi trường đã cài.

```bash
python -m src.moc_1 --download
```

Lệnh lưu Excel tại `data/raw/online_retail_II.xlsx` và JSON tại `data/checks/kiem_tra_du_lieu.json`. Git bỏ qua hai thư mục cục bộ này.

## Tải thủ công

Tải ZIP từ trang UCI, giải nén workbook và đặt vào `data/raw/`. Chạy `python -m src.moc_1` từ thư mục gốc để kiểm tra. Với workbook lưu ở vị trí khác, dùng `python -m src.moc_1 --file "đường_dẫn/online_retail_II.xlsx"`.

Khi chạy với workbook gốc, hai sheet lần lượt có **525.461** và **541.910** dòng. So sánh SHA-256 trong JSON mới với bản kiểm tra gốc để xác nhận cùng một file. Nếu lệnh báo tổng dòng khác mốc UCI, kiểm tra lại file đã tải trước khi sử dụng.
