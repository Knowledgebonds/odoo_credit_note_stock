from odoo import models, fields


class ResCompany(models.Model):
    _inherit = 'res.company'

    auto_create_picking_from_refund = fields.Boolean(
        string='Auto-create Stock Pickings from Refunds',
        default=True,
        help='Automatically create stock pickings when posting credit notes or vendor refunds'
    )


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    auto_create_picking_from_refund = fields.Boolean(
        related='company_id.auto_create_picking_from_refund',
        readonly=False,
        string='Auto-create Stock Pickings',
        help='Automatically create delivery orders from customer credit notes '
             'and receipts from vendor refunds'
    )
