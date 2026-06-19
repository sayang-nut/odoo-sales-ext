from odoo import models, fields, api
from datetime import date, timedelta

class SaleOrderExtension(models.Model):
    _inherit = 'sale.order'

    # Field 1: Ghi chú nội bộ
    internal_note = fields.Text(
        string='Ghi chú nội bộ',
        help='Ghi chú nội bộ, không hiển thị với khách hàng'
    )

    # Field 2: Mức độ ưu tiên
    priority_level = fields.Selection([
        ('low', 'Thấp'),
        ('medium', 'Trung bình'),
        ('high', 'Cao'),
    ], string='Mức độ ưu tiên', default='low')

    # Field 3: Ngày giao hàng dự kiến
    expected_delivery = fields.Date(
        string='Ngày giao hàng dự kiến'
    )

    # Button action: Xác nhận nhanh
    def action_quick_confirm(self):
        for order in self:
            # Tự động set ngày giao hàng = hôm nay + 3 ngày
            order.expected_delivery = date.today() + timedelta(days=3)
            # Xác nhận đơn hàng
            order.action_confirm()
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Thành công!',
                'message': f'Đơn hàng đã được xác nhận. Giao hàng dự kiến: {order.expected_delivery}',
                'type': 'success',
            }
        }


