# Odoo 18 - Auto Stock from Refunds Module

## Project Description

This is a complete Odoo 18 custom module that automatically creates receipts or deliveries based on customer credit notes or vendor returns.

**Core Functionality:**
- When you post a **Customer Credit Note** → automatically creates a **Delivery Order** (outgoing)
- When you post a **Vendor Return/Refund** → automatically creates a **Receipt** (incoming)

## What's Included

This project contains a complete, production-ready Odoo module with:

### Core Files
- **Module Structure** - Proper Odoo 18 module organization
- **Python Models** - Extended account.move, stock.picking, and res.config.settings
- **XML Views** - Enhanced UI for credit notes and pickings
- **Security** - Access rights and permissions
- **Configuration** - Settings to enable/disable automation

### Documentation
- **README.md** - Main module documentation
- **USER_GUIDE.md** - Comprehensive end-user guide
- **INSTALL.md** - Step-by-step installation instructions
- **OVERVIEW.md** - Complete technical overview
- **CHANGELOG.md** - Version history and roadmap
- **LICENSE** - LGPL-3 license

### Features
- Automatic stock picking creation on credit note/refund posting
- Full traceability between accounting and inventory
- Smart buttons to navigate between documents
- Configurable per company
- Multi-company support
- Comprehensive error handling
- Detailed logging

## Quick Start

1. **Copy the module** to your Odoo addons directory:
   ```bash
   cp -r auto_stock_from_refunds /path/to/odoo/addons/
   ```

2. **Restart Odoo** and update the apps list

3. **Install the module** from Apps menu (search: "Auto Stock from Refunds")

4. **Enable automation** in Inventory → Configuration → Settings

5. **Test it** by creating and posting a credit note with storable products

## Module Location

The complete module is in the `auto_stock_from_refunds/` directory.

## Documentation

- For installation instructions: See `auto_stock_from_refunds/INSTALL.md`
- For user guide: See `auto_stock_from_refunds/USER_GUIDE.md`
- For technical details: See `auto_stock_from_refunds/README.md`
- For complete overview: See `auto_stock_from_refunds/OVERVIEW.md`

## Requirements

- Odoo 18.0 or later
- Python 3.10+
- Required Odoo modules:
  - account (Accounting)
  - stock (Inventory)
  - sale_stock
  - purchase_stock

## License

LGPL-3 - See LICENSE file for details

## Support

For issues or questions, refer to the detailed documentation in the module directory
