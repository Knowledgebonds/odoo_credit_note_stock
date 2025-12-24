# Installation Guide

## Prerequisites

- Odoo 18.0 or later
- Required modules installed:
  - `account` (Accounting)
  - `stock` (Inventory)
  - `sale_stock` (Sales and Inventory integration)
  - `purchase_stock` (Purchase and Inventory integration)

## Installation Steps

### Method 1: Manual Installation

1. **Copy Module Files**
   ```bash
   cp -r auto_stock_from_refunds /path/to/odoo/addons/
   ```

2. **Restart Odoo Server**
   ```bash
   sudo systemctl restart odoo
   # or
   ./odoo-bin --stop
   ./odoo-bin --start
   ```

3. **Update Apps List**
   - Log in to Odoo as Administrator
   - Go to Apps menu
   - Click on "Update Apps List" (you may need to activate Developer Mode)
   - Confirm the update

4. **Install the Module**
   - In Apps menu, remove the "Apps" filter
   - Search for "Auto Stock from Refunds"
   - Click Install

### Method 2: Command Line Installation

```bash
./odoo-bin -d your_database -i auto_stock_from_refunds --stop-after-init
```

## Post-Installation Configuration

1. **Enable the Feature**
   - Go to Inventory → Configuration → Settings
   - Scroll to "Automatic Stock Movements" section
   - Check "Auto-create Stock Pickings"
   - Click Save

2. **Verify Warehouse Configuration**
   - Ensure your warehouse has:
     - Incoming operation type (Receipts)
     - Outgoing operation type (Delivery Orders)
   - Default source and destination locations should be configured

3. **Check Partner Configuration** (Optional)
   - For custom locations per partner:
     - Go to Contacts
     - Open a partner
     - Set "Customer Location" (property_stock_customer)
     - Set "Supplier Location" (property_stock_supplier)

## Verification

To verify the installation:

1. Create a test customer credit note
2. Add a storable product
3. Post the credit note
4. Check if a delivery order was created automatically
5. Verify the smart button shows the stock picking count

## Troubleshooting

### Module not appearing in Apps list

- Ensure the module is in the correct addons path
- Check Odoo configuration file for addons_path
- Restart Odoo server
- Update Apps list again

### Installation fails

- Check server logs: `tail -f /var/log/odoo/odoo-server.log`
- Verify all dependencies are installed
- Ensure database user has correct permissions

### No pickings created after installation

- Enable the feature in Inventory settings
- Check that products are storable type (not service)
- Verify warehouse configuration is complete
- Review server logs for error messages

## Uninstallation

To uninstall the module:

1. Go to Apps
2. Find "Auto Stock from Refunds"
3. Click Uninstall
4. Confirm the action

**Note:** Existing links between credit notes and stock pickings will be preserved but no new automatic creation will occur.

## Support

For installation issues:
- Check server logs for detailed error messages
- Verify Odoo version compatibility
- Ensure all required modules are installed and up to date
