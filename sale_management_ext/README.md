# 🔧 Sale Management Extension - Odoo 18 Custom Module

Custom module mở rộng module Sales của Odoo 18 CE,
thêm các tính năng quản lý đơn hàng nội bộ.

## ✨ Tính năng

- **Ghi chú nội bộ**: Thêm field ghi chú không hiển thị với khách hàng
- **Mức độ ưu tiên**: Phân loại đơn hàng theo mức Thấp/Trung bình/Cao
- **Ngày giao hàng dự kiến**: Theo dõi ngày giao hàng kế hoạch
- **Nút Xác nhận nhanh**: Tự động set ngày giao = hôm nay + 3 ngày và confirm đơn

## 🛠️ Tech Stack

- **Odoo**: 18.0 Community Edition
- **Language**: Python 3, XML (QWeb/View)
- **Database**: PostgreSQL (via Odoo ORM)

## 📁 Cấu trúc module
sale_management_ext/

├── manifest.py          # Khai báo module

├── init.py

├── models/

│   ├── init.py

│   └── sale_order.py        # Extend sale.order model

├── views/

│   └── sale_order_views.xml # Extend form/list view

└── security/

└── ir.model.access.csv  # Phân quyền
## 🚀 Cài đặt

1. Copy thư mục `sale_management_ext` vào `custom-addons/`
2. Thêm đường dẫn vào `odoo.conf`:
addons_path = .../addons,.../custom-addons
3. Restart Odoo service
4. Vào **Apps → Update Apps List**
5. Tìm **Sale Management Extension** → **Activate**

## 💡 Kỹ thuật áp dụng

- **Model inheritance** (`_inherit`): Mở rộng model có sẵn không sửa code gốc
- **View inheritance** (XPath): Chèn UI vào đúng vị trí trong form view
- **Odoo ORM fields**: `fields.Text`, `fields.Selection`, `fields.Date`
- **Business logic**: Method Python xử lý button action
