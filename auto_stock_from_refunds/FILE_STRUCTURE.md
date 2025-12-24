# File Structure

```
auto_stock_from_refunds/
│
├── __init__.py                                 # Module initialization
├── __manifest__.py                             # Module declaration and metadata
├── LICENSE                                     # LGPL-3 license file
│
├── README.md                                   # Main documentation
├── USER_GUIDE.md                               # End-user documentation
├── INSTALL.md                                  # Installation instructions
├── OVERVIEW.md                                 # Technical overview
├── CHANGELOG.md                                # Version history
├── FILE_STRUCTURE.md                           # This file
│
├── models/                                     # Python models directory
│   ├── __init__.py                            # Models initialization
│   ├── account_move.py                        # Core logic - account.move extension (300+ lines)
│   │                                          # - Automatic picking creation
│   │                                          # - Customer refund → delivery
│   │                                          # - Vendor refund → receipt
│   │                                          # - Stock move creation
│   │                                          # - Validation and error handling
│   │
│   ├── stock_picking.py                       # stock.picking extension
│   │                                          # - Link to source refund
│   │                                          # - Auto-generated flag
│   │                                          # - Navigation actions
│   │
│   └── res_config_settings.py                 # Configuration settings
│                                              # - Company-level automation toggle
│                                              # - Settings UI integration
│
├── views/                                      # XML view definitions
│   ├── account_move_views.xml                # Credit note enhancements
│   │                                          # - Smart button for pickings
│   │                                          # - Notebook tab for related pickings
│   │                                          # - Kanban and tree views
│   │
│   ├── stock_picking_views.xml               # Stock picking enhancements
│   │                                          # - Source refund button
│   │                                          # - Auto-generated badge
│   │                                          # - Filter for auto-generated
│   │
│   └── res_config_settings_views.xml         # Settings view
│                                              # - Automation toggle UI
│                                              # - Help text and descriptions
│
├── security/                                   # Security and access rights
│   └── ir.model.access.csv                    # Access control lists
│                                              # - Model permissions
│                                              # - Group access rules
│
└── static/                                     # Static assets
    └── description/                           # App Store assets
        ├── index.html                         # Module description page
        │                                      # - Features showcase
        │                                      # - Screenshots placeholder
        │                                      # - Usage instructions
        │
        └── icon.png                           # Module icon (256x256)
                                              # - Displayed in Apps menu
```

## File Purposes

### Core Module Files

| File | Lines | Purpose |
|------|-------|---------|
| `__manifest__.py` | 35 | Module metadata, dependencies, and data files |
| `__init__.py` | 1 | Import models package |

### Models (Business Logic)

| File | Lines | Purpose |
|------|-------|---------|
| `models/__init__.py` | 3 | Import all model extensions |
| `models/account_move.py` | 300+ | **Main logic**: Automatic picking creation |
| `models/stock_picking.py` | 40 | Picking extensions and reverse relation |
| `models/res_config_settings.py` | 25 | Configuration settings |

### Views (User Interface)

| File | Lines | Purpose |
|------|-------|---------|
| `views/account_move_views.xml` | 80 | Credit note UI enhancements |
| `views/stock_picking_views.xml` | 60 | Picking UI enhancements |
| `views/res_config_settings_views.xml` | 30 | Settings UI |

### Documentation

| File | Lines | Purpose |
|------|-------|---------|
| `README.md` | 200+ | Main documentation |
| `USER_GUIDE.md` | 500+ | Comprehensive user guide |
| `INSTALL.md` | 150+ | Installation instructions |
| `OVERVIEW.md` | 700+ | Complete technical overview |
| `CHANGELOG.md` | 80+ | Version history |
| `FILE_STRUCTURE.md` | 150+ | This structure guide |

## Key Code Locations

### Automatic Picking Creation
**File:** `models/account_move.py`
**Method:** `_post()`
**Line:** ~45

### Customer Credit Note Handler
**File:** `models/account_move.py`
**Method:** `_create_delivery_from_customer_refund()`
**Line:** ~80

### Vendor Refund Handler
**File:** `models/account_move.py`
**Method:** `_create_receipt_from_vendor_refund()`
**Line:** ~130

### Stock Move Creation
**File:** `models/account_move.py`
**Method:** `_create_stock_moves()`
**Line:** ~180

### Configuration Setting
**File:** `models/res_config_settings.py`
**Class:** `ResCompany`
**Field:** `auto_create_picking_from_refund`

### Smart Button (Credit Note)
**File:** `views/account_move_views.xml`
**XPath:** `//header`
**Widget:** Stock Pickings button

### Auto-Generated Filter (Picking)
**File:** `views/stock_picking_views.xml`
**XPath:** `//filter[@name='late']`
**Filter:** Auto-generated from Refunds

## Dependencies Graph

```
account_move.py
    ↓ extends
account.move (from 'account' module)
    ↓ creates
stock.picking (from 'stock' module)
    ↓ creates
stock.move (from 'stock' module)
    ↓ uses
product.product (from 'product' module)
```

## Data Flow

```
1. User posts credit note
    ↓
2. account.move._post() called
    ↓
3. Module intercepts via inheritance
    ↓
4. _should_auto_create_picking() validates
    ↓
5. _auto_create_stock_picking() orchestrates
    ↓
6. _create_delivery_from_customer_refund() or
   _create_receipt_from_vendor_refund() executes
    ↓
7. stock.picking record created
    ↓
8. _create_stock_moves() adds move lines
    ↓
9. picking.action_confirm() confirms
    ↓
10. Message posted to chatter
    ↓
11. User sees smart button with count
```

## Module Size

| Component | Files | Lines | Size |
|-----------|-------|-------|------|
| Python Code | 4 | ~400 | ~12 KB |
| XML Views | 3 | ~170 | ~8 KB |
| Documentation | 6 | ~2000 | ~120 KB |
| Total | 13 | ~2570 | ~140 KB |

## Installation Footprint

| Resource | Size |
|----------|------|
| Disk Space | ~150 KB |
| Database Tables | 0 new (extends existing) |
| Database Columns | 3 new |
| Views | 6 inherited |
| Cron Jobs | 0 |
| External Dependencies | 0 |

## Modification Points

To customize this module, focus on these files:

1. **Business Rules**: `models/account_move.py`
   - Method: `_should_auto_create_picking()`
   - Add custom validation logic

2. **Location Selection**: `models/account_move.py`
   - Methods: `_create_delivery_from_customer_refund()` and `_create_receipt_from_vendor_refund()`
   - Customize source/destination locations

3. **Stock Move Data**: `models/account_move.py`
   - Method: `_create_stock_moves()`
   - Add custom fields to moves

4. **UI Elements**: `views/*.xml`
   - Add custom fields, buttons, or tabs

5. **Configuration**: `models/res_config_settings.py`
   - Add more settings options

## Testing Files Needed (Not Included)

To add automated tests, create:

```
tests/
├── __init__.py
├── test_customer_refund.py      # Test customer credit notes
├── test_vendor_refund.py        # Test vendor refunds
├── test_configuration.py        # Test settings
└── test_errors.py               # Test error handling
```

## Future Additions (Roadmap)

Potential new files in future versions:

```
wizards/                         # Interactive wizards
├── __init__.py
└── auto_validate_wizard.py     # Auto-validate pickings

data/                            # Demo/default data
├── demo_data.xml
└── default_config.xml

reports/                         # Custom reports
├── __init__.py
└── auto_stock_report.py        # Analytics

controllers/                     # Web controllers
├── __init__.py
└── portal_return.py            # Customer portal
```

## Quick Reference

**Need to:**

| Task | File to Edit |
|------|--------------|
| Change when pickings are created | `models/account_move.py` → `_should_auto_create_picking()` |
| Modify picking data | `models/account_move.py` → `_create_delivery_from_customer_refund()` or `_create_receipt_from_vendor_refund()` |
| Add UI elements | `views/account_move_views.xml` or `views/stock_picking_views.xml` |
| Add configuration options | `models/res_config_settings.py` and `views/res_config_settings_views.xml` |
| Change permissions | `security/ir.model.access.csv` |
| Update description | `static/description/index.html` |
| Add dependencies | `__manifest__.py` → `depends` list |

---

**Last Updated:** 2024-12-24
**Module Version:** 18.0.1.0.0
