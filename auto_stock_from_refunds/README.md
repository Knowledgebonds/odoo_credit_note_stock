# Auto Stock from Refunds

## Overview

This Odoo 18 module automatically creates stock movements (receipts or deliveries) when posting customer credit notes or vendor returns. It streamlines the returns process by eliminating manual stock picking creation.

## Features

### Automatic Stock Creation

- **Customer Credit Notes** → Automatically creates **Delivery Orders** (outgoing)
- **Vendor Returns/Refunds** → Automatically creates **Receipts** (incoming)

### Key Capabilities

- Automatic stock picking creation on credit note/refund posting
- Configurable automation per company
- Full traceability between credit notes and stock pickings
- Multi-company support
- Only processes storable products (product, consumable)
- Detailed logging and error handling

## Installation

1. Copy the `auto_stock_from_refunds` folder to your Odoo addons directory
2. Update your apps list: Go to Apps → Update Apps List
3. Search for "Auto Stock from Refunds"
4. Click Install

## Dependencies

This module requires the following Odoo modules:
- `account` - Accounting
- `stock` - Inventory
- `sale_stock` - Sales and Inventory integration
- `purchase_stock` - Purchase and Inventory integration

## Configuration

### Enable/Disable Automation

1. Go to **Inventory → Configuration → Settings**
2. Find the **Automatic Stock Movements** section
3. Check/uncheck **Auto-create Stock Pickings**
4. Click Save

The automation can be configured per company in multi-company environments.

## Usage

### Customer Credit Notes (Outgoing Delivery)

1. Create a customer credit note (Accounting → Customers → Credit Notes)
2. Add products to the credit note lines
3. Post the credit note
4. A delivery order is automatically created with:
   - Same partner as the credit note
   - Products and quantities from the credit note
   - Outgoing operation type
   - Source location: Stock
   - Destination: Customer location

### Vendor Returns (Incoming Receipt)

1. Create a vendor refund (Accounting → Vendors → Refunds)
2. Add products to the refund lines
3. Post the refund
4. A receipt is automatically created with:
   - Same partner as the refund
   - Products and quantities from the refund
   - Incoming operation type
   - Source location: Supplier location
   - Destination: Stock

### Viewing Auto-generated Pickings

#### From Credit Note/Refund:
- Open the credit note or refund
- Click the **Stock Pickings** smart button at the top
- Or view the **Auto Stock Pickings** tab

#### From Stock Picking:
- Open the stock picking
- If auto-generated, an info banner displays the source refund
- Click **View Source Refund** button to open the originating document

### Filtering Auto-generated Pickings

In the Inventory module:
1. Go to **Inventory → Operations → Transfers**
2. Click **Filters**
3. Select **Auto-generated from Refunds**

## Technical Details

### Models Extended

#### account.move
- `auto_stock_picking_ids` - One2many relation to created pickings
- `auto_stock_picking_count` - Count of related pickings
- `_post()` - Overridden to trigger automatic creation
- `_should_auto_create_picking()` - Validation logic
- `_auto_create_stock_picking()` - Main creation method
- `_create_delivery_from_customer_refund()` - Customer refund handler
- `_create_receipt_from_vendor_refund()` - Vendor refund handler
- `_create_stock_moves()` - Stock move line creation
- `action_view_auto_stock_pickings()` - View action for pickings

#### stock.picking
- `refund_move_id` - Many2one relation to source refund
- `is_auto_generated` - Boolean flag for filtering
- `action_view_source_refund()` - View action for source document

#### res.company
- `auto_create_picking_from_refund` - Enable/disable automation

#### res.config.settings
- Configuration interface for the automation setting

### Business Logic

The module only creates stock pickings when:
1. The automation is enabled in settings
2. The move type is `out_refund` (customer credit note) or `in_refund` (vendor refund)
3. The move has invoice lines with products
4. At least one product is storable (type = 'product' or 'consu')

### Stock Move Creation

- Only storable products are included
- Quantities must be positive
- Product UOM is respected
- Moves are automatically confirmed after creation

### Error Handling

- Comprehensive error checking for missing configurations
- Detailed logging for troubleshooting
- User-friendly error messages
- Graceful failure (doesn't block credit note posting)

## Troubleshooting

### No picking is created

**Check:**
1. Is automation enabled in Inventory settings?
2. Does the warehouse have incoming/outgoing operation types?
3. Are the products storable (not service type)?
4. Are product quantities positive?
5. Check server logs for error messages

### Wrong locations used

**Check:**
1. Partner configuration (property_stock_customer, property_stock_supplier)
2. Warehouse configuration (default locations)
3. Operation type configuration

### Permission errors

**Ensure users have:**
- Inventory User rights (to create pickings)
- Accounting rights (to post credit notes)

## Support and Contributions

For issues, questions, or contributions:
- Review server logs for detailed error messages
- Check Odoo documentation for warehouse and partner configuration
- Verify all dependencies are properly installed

## License

LGPL-3

## Author

Your Company - https://www.yourcompany.com

## Version History

### 18.0.1.0.0
- Initial release for Odoo 18
- Customer credit note → Delivery order
- Vendor refund → Receipt
- Configuration settings
- UI enhancements and traceability
