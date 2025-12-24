# Quick Reference Card

## 📦 Auto Stock from Refunds - Odoo 18

**Version:** 18.0.1.0.0 | **License:** LGPL-3

---

## ⚡ What It Does

| Action | Result |
|--------|--------|
| Post Customer Credit Note | → Creates Delivery Order (outgoing) |
| Post Vendor Refund | → Creates Receipt (incoming) |

---

## 🚀 Quick Start

### Installation (3 steps)
```bash
# 1. Copy module
cp -r auto_stock_from_refunds /path/to/odoo/addons/

# 2. Restart Odoo
sudo systemctl restart odoo

# 3. Install from Apps menu
Apps → Update Apps List → Search "Auto Stock" → Install
```

### Configuration (1 step)
```
Inventory → Configuration → Settings
→ Automatic Stock Movements
→ ☑ Auto-create Stock Pickings
→ Save
```

---

## 📖 Usage

### Customer Return
1. Create credit note (Accounting → Customers → Credit Notes)
2. Add products and quantities
3. Click **Confirm**
4. ✓ Delivery order created automatically

### Vendor Return
1. Create refund (Accounting → Vendors → Refunds)
2. Add products and quantities
3. Click **Confirm**
4. ✓ Receipt created automatically

### View Created Pickings
- Click **Stock Pickings** smart button on credit note
- Or check **Auto Stock Pickings** tab

---

## 🔧 Key Features

✅ Automatic creation on posting
✅ Full traceability
✅ Multi-company support
✅ Only storable/consumable products
✅ Configurable per company
✅ Smart buttons and filters
✅ Comprehensive error handling

---

## 🗂️ Module Structure

```
auto_stock_from_refunds/
├── models/
│   ├── account_move.py          (Core logic)
│   ├── stock_picking.py         (Extensions)
│   └── res_config_settings.py  (Config)
├── views/                       (UI)
├── security/                    (Access)
└── static/description/          (Docs)
```

---

## 🔑 Key Methods

| Method | Location | Purpose |
|--------|----------|---------|
| `_post()` | account_move.py | Trigger point |
| `_should_auto_create_picking()` | account_move.py | Validation |
| `_create_delivery_from_customer_refund()` | account_move.py | Customer handler |
| `_create_receipt_from_vendor_refund()` | account_move.py | Vendor handler |
| `_create_stock_moves()` | account_move.py | Move creation |

---

## ⚙️ Configuration Options

### Company Setting
**Path:** `res.company.auto_create_picking_from_refund`
**Default:** `True`
**Type:** Boolean

### Where to Configure
**UI:** Inventory → Configuration → Settings → Automatic Stock Movements

---

## 📊 What Gets Created

### For Customer Credit Note (out_refund)
```
Stock Picking:
├── Type: Delivery Order (outgoing)
├── Partner: From credit note
├── Location: Stock → Customer
├── Products: Only storable/consumable
└── State: Confirmed
```

### For Vendor Refund (in_refund)
```
Stock Picking:
├── Type: Receipt (incoming)
├── Partner: From refund
├── Location: Supplier → Stock
├── Products: Only storable/consumable
└── State: Confirmed
```

---

## 🛡️ Business Rules

**Picking is created ONLY when:**
- ✓ Automation is enabled in settings
- ✓ Move type is `out_refund` or `in_refund`
- ✓ At least one storable/consumable product exists
- ✓ Quantities are positive
- ✓ Warehouse is configured properly

**Picking is NOT created when:**
- ✗ Automation is disabled
- ✗ Only service products
- ✗ Zero or negative quantities
- ✗ Warehouse not configured

---

## 🔍 Filtering & Finding

### Filter Auto-Generated Pickings
```
Inventory → Operations → Transfers
→ Filters → "Auto-generated from Refunds"
```

### From Credit Note to Picking
```
Credit Note → Stock Pickings button (top right)
```

### From Picking to Credit Note
```
Stock Picking → View Source Refund button
```

---

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| No picking created | Check: Automation enabled? Storable products? Warehouse configured? |
| Wrong location | Check partner location settings and warehouse config |
| Permission error | Ensure user has Inventory User rights |
| Error on posting | Check server logs: `tail -f /var/log/odoo/odoo-server.log` |

---

## 📝 Required Permissions

| User Role | Required Access |
|-----------|----------------|
| Accountant | `account.group_account_invoice` |
| Warehouse Staff | `stock.group_stock_user` |

---

## 🔗 Dependencies

| Module | Purpose |
|--------|---------|
| `account` | Accounting operations |
| `stock` | Inventory operations |
| `sale_stock` | Sales integration |
| `purchase_stock` | Purchase integration |

---

## 📚 Documentation Files

| File | Content |
|------|---------|
| `README.md` | Main documentation |
| `USER_GUIDE.md` | End-user guide (500+ lines) |
| `INSTALL.md` | Installation steps |
| `OVERVIEW.md` | Technical overview (700+ lines) |
| `CHANGELOG.md` | Version history |
| `FILE_STRUCTURE.md` | Code structure |
| `QUICK_REFERENCE.md` | This file |

---

## 💡 Pro Tips

1. **Test First**: Create test credit note before using in production
2. **Check Logs**: Monitor logs for any errors during creation
3. **Custom Locations**: Set partner-specific locations for regular customers
4. **Modify Pickings**: Auto-created pickings can be edited before validation
5. **Use Filters**: Use the auto-generated filter to track all automated movements

---

## 🔄 Workflow Diagram

```
┌─────────────────────┐
│  Post Credit Note   │
└──────────┬──────────┘
           │
           ↓
┌─────────────────────┐
│   Validation Check  │
│  (config, products) │
└──────────┬──────────┘
           │
           ↓
┌─────────────────────┐
│  Create Picking     │
│  (type, location)   │
└──────────┬──────────┘
           │
           ↓
┌─────────────────────┐
│  Create Stock Moves │
│  (per invoice line) │
└──────────┬──────────┘
           │
           ↓
┌─────────────────────┐
│  Confirm Picking    │
└──────────┬──────────┘
           │
           ↓
┌─────────────────────┐
│  Post Message       │
│  (chatter)          │
└─────────────────────┘
```

---

## 🎯 One-Line Summary

**Automatically converts accounting returns into inventory movements.**

---

## 📞 Support

- Check documentation in module directory
- Review server logs for errors
- Test in development environment first
- Verify warehouse and partner configuration

---

## 🗓️ Version Info

- **Current Version:** 18.0.1.0.0
- **Release Date:** 2024-12-24
- **Odoo Version:** 18.0+
- **Python Version:** 3.10+

---

## 📝 Quick Commands

### Enable Module
```bash
./odoo-bin -d database -i auto_stock_from_refunds
```

### Check Logs
```bash
tail -f /var/log/odoo/odoo-server.log | grep auto_stock
```

### Database Check
```sql
SELECT name, auto_create_picking_from_refund
FROM res_company;
```

---

**Print this page for quick reference while working with the module!**
