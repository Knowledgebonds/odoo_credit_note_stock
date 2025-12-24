from odoo import models, fields, api


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    refund_move_id = fields.Many2one(
        'account.move',
        string='Source Refund',
        help='Credit note or vendor refund that generated this picking',
        readonly=True,
        copy=False
    )
    is_auto_generated = fields.Boolean(
        string='Auto-generated',
        compute='_compute_is_auto_generated',
        store=True,
        help='True if this picking was automatically generated from a refund'
    )

    @api.depends('refund_move_id')
    def _compute_is_auto_generated(self):
        for picking in self:
            picking.is_auto_generated = bool(picking.refund_move_id)

    def action_view_source_refund(self):
        """Action to view the source refund/credit note."""
        self.ensure_one()

        if not self.refund_move_id:
            return {'type': 'ir.actions.act_window_close'}

        action = self.env.ref('account.action_move_journal_line').read()[0]
        action['views'] = [(self.env.ref('account.view_move_form').id, 'form')]
        action['res_id'] = self.refund_move_id.id

        return action
