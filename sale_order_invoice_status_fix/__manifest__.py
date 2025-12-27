{
    'name': 'Sale Order Invoice Status Fix',
    'version': '15.0.1.0.0',
    'category': 'Sales',
    'summary': 'Fix CacheMiss error on invoice_status for new orders',
    'description': """
        Este modulo corrige el bug de Odoo 15 donde se produce un error
        CacheMiss al intentar acceder a invoice_status de _origin en
        ordenes de venta nuevas.

        Error original:
        odoo.exceptions.CacheMiss: 'sale.order(XXXXX,).invoice_status'

        Linea problematica en addons/sale/models/sale_order.py:561
    """,
    'author': '2Market',
    'website': 'https://github.com/ehar78/odoo-parche-v15',
    'depends': ['sale'],
    'data': [],
    'installable': True,
    'auto_install': True,
    'license': 'LGPL-3',
}
