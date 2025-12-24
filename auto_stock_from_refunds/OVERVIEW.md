# Auto Stock from Refunds - Complete Overview

## Module Summary

**Name:** Auto Stock from Refunds
**Version:** 18.0.1.0.0
**Category:** Inventory/Inventory
**License:** LGPL-3
**Odoo Version:** 18.0+

## Purpose

This module bridges the gap between accounting and inventory by automatically creating stock movements when processing customer returns or vendor refunds. It eliminates manual double-entry and ensures consistency between financial and inventory records.

## Business Problem Solved

### Before This Module:
1. Accountant posts a customer credit note
2. Warehouse manager must manually create a delivery order
3. Risk of quantity mismatches
4. Double data entry
5. Potential for inventory discrepancies

### With This Module:
1. Accountant posts a customer credit note
2. ✅ Delivery order created automatically
3. ✅ Exact quantities match
4. ✅ No duplicate work
5. ✅ Perfect inventory accuracy

## How It Works

### Technical Flow

```
Customer Credit Note (out_refund)
    ↓
[Module Intercepts _post() method]
    ↓
[Validates configuration & products]
    ↓
[Creates Stock Picking]
    ↓
[Creates Stock Moves per invoice line]
    ↓
[Confirms picking]
    ↓
✓ Delivery Order Ready
```

```
Vendor Refund (in_refund)
    ↓
[Module Intercepts _post() method]
    ↓
[Validates configuration & products]
    ↓
[Creates Stock Picking]
    ↓
[Creates Stock Moves per bill line]
    ↓
[Confirms picking]
    ↓
✓ Receipt Ready
```

## Module Architecture

### File Structure

```
auto_stock_from_refunds/
├── __init__.py                          # Module initialization
├── __manifest__.py                      # Module declaration
├── models/
│   ├── __init__.py                      # Models initialization
│   ├── account_move.py                  # Core logic (300+ lines)
│   ├── stock_picking.py                 # Picking extensions
│   └── res_config_settings.py          # Configuration
├── views/
│   ├── account_move_views.xml          # Credit note UI
│   ├── stock_picking_views.xml         # Picking UI
│   └── res_config_settings_views.xml   # Settings UI
├── security/
│   └── ir.model.access.csv             # Access rights
├── static/
│   └── description/
│       ├── index.html                   # App store page
│       └── icon.png                     # Module icon
├── README.md                            # Main documentation
├── USER_GUIDE.md                        # End-user guide
├── INSTALL.md                           # Installation instructions
├── CHANGELOG.md                         # Version history
├── OVERVIEW.md                          # This file
└── LICENSE                              # LGPL-3 license
```

### Key Components

#### 1. account_move.py (Core Logic)

**New Fields:**
- `auto_stock_picking_ids` - Relation to created pickings
- `auto_stock_picking_count` - Smart button counter

**Key Methods:**
- `_post()` - Overridden to trigger automation
- `_should_auto_create_picking()` - Validation logic
- `_auto_create_stock_picking()` - Main orchestrator
- `_create_delivery_from_customer_refund()` - Customer return handler
- `_create_receipt_from_vendor_refund()` - Vendor return handler
- `_create_stock_moves()` - Move creation
- `action_view_auto_stock_pickings()` - UI action

**Business Rules:**
- Only processes if automation enabled
- Only for out_refund and in_refund types
- Only for storable/consumable products
- Only positive quantities
- Comprehensive error handling

#### 2. stock_picking.py

**New Fields:**
- `refund_move_id` - Link back to source refund
- `is_auto_generated` - Flag for filtering

**Key Methods:**
- `action_view_source_refund()` - Navigate to refund

#### 3. res_config_settings.py

**Configuration:**
- Company-level setting
- Enable/disable automation
- Accessible via Inventory settings

### Database Schema

**account_move:**
```sql
-- No new columns (uses One2many reverse relation)
```

**stock_picking:**
```sql
ALTER TABLE stock_picking
ADD COLUMN refund_move_id INTEGER REFERENCES account_move(id);

ALTER TABLE stock_picking
ADD COLUMN is_auto_generated BOOLEAN COMPUTED STORED;
```

**res_company:**
```sql
ALTER TABLE res_company
ADD COLUMN auto_create_picking_from_refund BOOLEAN DEFAULT TRUE;
```

## Workflow Scenarios

### Scenario 1: Standard Customer Return

**Input:**
- Customer: John Doe
- Product: Office Chair
- Quantity: 2
- Unit Price: $150

**Process:**
1. Create credit note with above details
2. Post credit note

**Output:**
- Delivery order created
- Origin: Credit note reference
- Partner: John Doe
- Product: 2x Office Chair
- Location: Stock → Customers
- State: Confirmed (ready to process)

### Scenario 2: Vendor Return with Multiple Products

**Input:**
- Vendor: Office Supplies Ltd
- Products:
  - Pens: 100 units @ $0.50
  - Notebooks: 50 units @ $2.00
  - Staplers: 10 units @ $5.00

**Process:**
1. Create vendor refund with all products
2. Post refund

**Output:**
- Receipt created with all 3 products
- Origin: Vendor refund reference
- Location: Suppliers → Stock
- Ready to process return shipment

### Scenario 3: Mixed Product Types

**Input:**
- Products:
  - Hardware (storable): 5 units
  - Installation (service): 1 unit
  - Cables (consumable): 10 units

**Process:**
1. Create credit note with all products
2. Post credit note

**Output:**
- Delivery order created with:
  - Hardware: ✓ Included
  - Installation: ✗ Excluded (service)
  - Cables: ✓ Included (consumable)

## Configuration Options

### Company Settings

**Location:** Inventory → Configuration → Settings → Automatic Stock Movements

**Option:** Auto-create Stock Pickings from Refunds
- **Type:** Boolean
- **Default:** Enabled
- **Scope:** Per company
- **Effect:** When enabled, automatic creation happens

### Partner Settings (Optional)

Partners can have custom locations:
- `property_stock_customer` - Custom customer location
- `property_stock_supplier` - Custom supplier location

If not set, system defaults are used.

### Warehouse Settings (Required)

Each warehouse must have:
- **Incoming Type:** Receipts operation
- **Outgoing Type:** Delivery Orders operation
- **Default Locations:** Properly configured

## Integration Points

### Integrated Modules

**Required:**
1. `account` - Accounting base
2. `stock` - Inventory base
3. `sale_stock` - Sales-Inventory link
4. `purchase_stock` - Purchase-Inventory link

**Compatible With:**
- Quality Control modules
- Multi-warehouse setups
- Product variants
- Serial/lot tracking (manual assignment during validation)
- Multi-currency (amounts not used in picking)
- Multi-company operations

### API Hooks

The module hooks into:
- `account.move._post()` - Main trigger point
- Standard Odoo ORM methods
- No custom RPC calls or external APIs

## Performance Considerations

### Impact

**Minimal Performance Impact:**
- Trigger only on credit note posting (infrequent operation)
- Single database transaction
- No complex calculations
- Efficient ORM usage

**Scalability:**
- Works with any database size
- No batch jobs or cron tasks
- Real-time processing
- No performance degradation over time

### Resource Usage

- **CPU:** Negligible (simple ORM operations)
- **Memory:** Minimal (single picking creation)
- **Database:** 2-3 additional rows per credit note
- **Network:** None (local operations only)

## Security & Permissions

### Required Permissions

**For Accountants:**
- `account.group_account_invoice` - Post credit notes

**For Warehouse Staff:**
- `stock.group_stock_user` - View and process pickings

### Security Features

- Respects Odoo's standard access rights
- Company isolation (multi-company)
- No bypass of standard security
- Audit trail via chatter messages

## Maintenance & Support

### Logging

**Log Level:** INFO
**Logger Name:** `auto_stock_from_refunds`

**Logged Events:**
- Successful picking creation
- Error conditions
- Validation failures

**Example Log:**
```
INFO auto_stock_from_refunds: Auto-created delivery order WH/OUT/00123
from customer credit note RINV/2024/00456
```

### Monitoring

**Health Checks:**
1. Configuration status (enabled/disabled)
2. Warehouse setup completeness
3. Recent errors in logs
4. Creation success rate

**Key Metrics:**
- Number of auto-created pickings per day
- Failure rate
- Average processing time
- Most common products returned

## Upgrade Path

### From Previous Versions

This is the initial release (18.0.1.0.0), but future upgrades will:
- Preserve existing data
- Maintain backward compatibility
- Provide migration scripts if needed

### Customization Points

**Easy to Extend:**
1. Add custom validation logic in `_should_auto_create_picking()`
2. Modify location selection in creation methods
3. Add custom fields to track additional info
4. Override methods for custom business rules

**Example Extension:**
```python
class AccountMove(models.Model):
    _inherit = 'account.move'

    def _should_auto_create_picking(self):
        res = super()._should_auto_create_picking()
        # Add custom logic
        if self.partner_id.auto_return_disabled:
            return False
        return res
```

## Testing Recommendations

### Test Scenarios

1. **Basic Customer Return**
   - Create and post credit note
   - Verify delivery created
   - Validate quantities match

2. **Basic Vendor Return**
   - Create and post refund
   - Verify receipt created
   - Check locations correct

3. **Multiple Products**
   - Mixed product types
   - Verify only storable products included

4. **Configuration Toggle**
   - Disable automation
   - Verify no pickings created
   - Re-enable and test

5. **Error Handling**
   - Missing warehouse config
   - Invalid partner
   - Zero quantities

6. **Multi-Company**
   - Test in company A
   - Test in company B
   - Verify isolation

### Test Data Requirements

- At least 2 partners (1 customer, 1 supplier)
- 3+ products (storable, consumable, service)
- Properly configured warehouse
- Test company with automation enabled

## Roadmap

### Version 18.0.1.1.0 (Planned)
- Auto-validation option
- Partial return handling improvements
- Email notifications

### Version 18.0.2.0.0 (Future)
- Quality control integration
- Lot/serial auto-assignment
- Advanced filtering options
- Custom workflow rules

### Version 18.0.3.0.0 (Future)
- Return portal for customers
- Mobile app integration
- Advanced analytics
- Batch processing tools

## Comparison with Alternatives

### Manual Process
- ❌ Time consuming
- ❌ Error prone
- ❌ Duplicate work
- ✅ Full control

### This Module
- ✅ Automatic
- ✅ Accurate
- ✅ Efficient
- ✅ Still have control (can modify picking)

### Custom Development
- ❌ Expensive
- ❌ Maintenance burden
- ❌ Testing required
- ✅ Fully customized

**Winner:** This module provides the best balance of automation and flexibility.

## Conclusion

The Auto Stock from Refunds module is a production-ready solution that:
- Solves a real business problem
- Integrates seamlessly with Odoo
- Requires minimal configuration
- Provides excellent value
- Is easy to maintain
- Scales with your business

It's ideal for any Odoo user processing returns and looking to:
- Save time
- Reduce errors
- Improve inventory accuracy
- Streamline workflows

---

**Ready to install?** See [INSTALL.md](INSTALL.md)
**Need help using it?** See [USER_GUIDE.md](USER_GUIDE.md)
**Want technical details?** See [README.md](README.md)
