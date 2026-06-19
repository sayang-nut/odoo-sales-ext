{
    'name': 'Sale Management Extension',
    'version': '18.0.1.0.0',
    'author': 'Tuong Dev',
    'license': 'LGPL-3',
    'category': 'Sales',
    'depends': ['sale'],
    'data': [
        'security/ir.model.access.csv',
        'views/sale_order_views.xml',
    ],
    'installable': True,
    'auto_install': False,
}
