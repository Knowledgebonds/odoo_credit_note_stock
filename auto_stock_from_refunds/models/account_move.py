from odoo import models, fields, api, _
from odoo.exceptions import UserError
import logging

_logger = logging.getLogger(__name__)


class AccountMove(models.Model):
    _inherit = 'account.move'

    auto_stock_picking_ids = fields.One2many(
        'stock.picking',
        'refund_move_id',
        string='Auto-generated Stock Pickings',
        help='Stock pickings automatically created from this credit note/refund'
    )
    auto_stock_picking_count = fields.Integer(
        string='Stock Picking Count',
        compute='_compute_auto_stock_picking_count'
    )

    @api.depends('auto_stock_picking_ids')
    def _compute_auto_stock_picking_count(self):
        for move in self:
            move.auto_stock_picking_count = len(move.auto_stock_picking_ids)

    def _post(self, soft=True):
        """Override _post to automatically create stock pickings for refunds."""
        posted = super()._post(soft=soft)

        for move in posted:
            if move.state == 'posted' and move._should_auto_create_picking():
                try:
                    move._auto_create_stock_picking()
                except Exception as e:
                    _logger.error(
                        f"Failed to auto-create stock picking for {move.name}: {str(e)}"
                    )

        return posted

    def _should_auto_create_picking(self):
        """Determine if a stock picking should be automatically created."""
        self.ensure_one()

        if not self.company_id.auto_create_picking_from_refund:
            return False

        if self.move_type not in ('out_refund', 'in_refund'):
            return False

        if not self.invoice_line_ids:
            return False

        has_storable_products = any(
            line.product_id and line.product_id.type in ('product', 'consu')
            for line in self.invoice_line_ids
        )

        return has_storable_products

    def _auto_create_stock_picking(self):
        """Create stock picking based on the refund type."""
        self.ensure_one()

        if self.move_type == 'out_refund':
            return self._create_delivery_from_customer_refund()
        elif self.move_type == 'in_refund':
            return self._create_receipt_from_vendor_refund()

    def _create_delivery_from_customer_refund(self):
        """Create outgoing delivery order from customer credit note."""
        self.ensure_one()

        if not self.partner_id:
            raise UserError(_('Partner is required to create a delivery order.'))

        picking_type = self.env['stock.picking.type'].search([
            ('code', '=', 'outgoing'),
            ('warehouse_id.company_id', '=', self.company_id.id)
        ], limit=1)

        if not picking_type:
            raise UserError(_(
                'No outgoing operation type found for company %s. '
                'Please configure your warehouse.'
            ) % self.company_id.name)

        location_dest = self.partner_id.property_stock_customer or \
                       self.env.ref('stock.stock_location_customers', raise_if_not_found=False)

        if not location_dest:
            raise UserError(_('Customer location not found.'))

        picking_vals = {
            'partner_id': self.partner_id.id,
            'picking_type_id': picking_type.id,
            'location_id': picking_type.default_location_src_id.id,
            'location_dest_id': location_dest.id,
            'origin': self.name,
            'refund_move_id': self.id,
            'move_type': 'direct',
            'company_id': self.company_id.id,
        }

        picking = self.env['stock.picking'].create(picking_vals)

        self._create_stock_moves(picking, picking_type.default_location_src_id)

        picking.action_confirm()

        _logger.info(
            f"Auto-created delivery order {picking.name} from customer credit note {self.name}"
        )

        self.message_post(
            body=_('Delivery order %s was automatically created.', picking.name),
            subject=_('Auto-generated Delivery')
        )

        return picking

    def _create_receipt_from_vendor_refund(self):
        """Create incoming receipt from vendor return/refund."""
        self.ensure_one()

        if not self.partner_id:
            raise UserError(_('Partner is required to create a receipt.'))

        picking_type = self.env['stock.picking.type'].search([
            ('code', '=', 'incoming'),
            ('warehouse_id.company_id', '=', self.company_id.id)
        ], limit=1)

        if not picking_type:
            raise UserError(_(
                'No incoming operation type found for company %s. '
                'Please configure your warehouse.'
            ) % self.company_id.name)

        location_src = self.partner_id.property_stock_supplier or \
                      self.env.ref('stock.stock_location_suppliers', raise_if_not_found=False)

        if not location_src:
            raise UserError(_('Supplier location not found.'))

        picking_vals = {
            'partner_id': self.partner_id.id,
            'picking_type_id': picking_type.id,
            'location_id': location_src.id,
            'location_dest_id': picking_type.default_location_dest_id.id,
            'origin': self.name,
            'refund_move_id': self.id,
            'move_type': 'direct',
            'company_id': self.company_id.id,
        }

        picking = self.env['stock.picking'].create(picking_vals)

        self._create_stock_moves(picking, picking_type.default_location_dest_id)

        picking.action_confirm()

        _logger.info(
            f"Auto-created receipt {picking.name} from vendor refund {self.name}"
        )

        self.message_post(
            body=_('Receipt %s was automatically created.', picking.name),
            subject=_('Auto-generated Receipt')
        )

        return picking

    def _create_stock_moves(self, picking, destination_location):
        """Create stock moves for the picking based on invoice lines."""
        self.ensure_one()

        StockMove = self.env['stock.move']

        for line in self.invoice_line_ids:
            if not line.product_id or line.product_id.type not in ('product', 'consu'):
                continue

            if line.quantity <= 0:
                continue

            move_vals = {
                'name': line.product_id.display_name,
                'product_id': line.product_id.id,
                'product_uom_qty': line.quantity,
                'product_uom': line.product_uom_id.id,
                'picking_id': picking.id,
                'location_id': picking.location_id.id,
                'location_dest_id': picking.location_dest_id.id,
                'company_id': self.company_id.id,
                'origin': self.name,
                'description_picking': line.name,
            }

            StockMove.create(move_vals)

    def action_view_auto_stock_pickings(self):
        """Action to view auto-generated stock pickings."""
        self.ensure_one()

        action = self.env.ref('stock.action_picking_tree_all').read()[0]

        if self.auto_stock_picking_count > 1:
            action['domain'] = [('id', 'in', self.auto_stock_picking_ids.ids)]
        elif self.auto_stock_picking_count == 1:
            action['views'] = [(self.env.ref('stock.view_picking_form').id, 'form')]
            action['res_id'] = self.auto_stock_picking_ids.id
        else:
            action = {'type': 'ir.actions.act_window_close'}

        return action
