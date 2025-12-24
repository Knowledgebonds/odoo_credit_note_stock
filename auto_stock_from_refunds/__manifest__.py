{
    'name': 'Auto Stock from Refunds',
    'version': '18.0.1.0.0',
    'category': 'Inventory/Inventory',
    'summary': 'Automatically create receipts/deliveries from credit notes and vendor returns',
    'description': """
        Automatic Stock Movement from Refunds
        ======================================

        This module automatically creates stock movements based on accounting transactions:

        * When you post a Customer Credit Note → automatically creates a Delivery Order (outgoing)
        * When you post a Vendor Return/Refund → automatically creates a Receipt (incoming)

        Features:
        ---------
        * Automatic stock picking creation on credit note posting
        * Configurable automation per company
        * Links between credit notes and stock pickings
        * Supports multi-company operations
        * Detailed logging and traceability
    """,
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'license': 'LGPL-3',
    'depends': [
        'account',
        'stock',
        'sale_stock',
        'purchase_stock',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/account_move_views.xml',
        'views/stock_picking_views.xml',
        'views/res_config_settings_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
