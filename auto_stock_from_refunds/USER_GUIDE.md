# User Guide - Auto Stock from Refunds

## Table of Contents

1. [Introduction](#introduction)
2. [Getting Started](#getting-started)
3. [Basic Operations](#basic-operations)
4. [Advanced Features](#advanced-features)
5. [Best Practices](#best-practices)
6. [FAQs](#faqs)

## Introduction

The Auto Stock from Refunds module automates the creation of stock movements when you process returns through the accounting system. This eliminates duplicate data entry and ensures your inventory always reflects your accounting transactions.

### Who Should Use This Module?

- Companies processing customer returns
- Businesses that return products to suppliers
- Organizations wanting to streamline returns workflow
- Teams looking to reduce manual data entry

## Getting Started

### Initial Setup

#### Step 1: Enable the Feature

1. Navigate to **Inventory** app
2. Go to **Configuration → Settings**
3. Scroll to **Automatic Stock Movements** section
4. Enable **Auto-create Stock Pickings**
5. Click **Save**

#### Step 2: Verify Warehouse Configuration

Ensure your warehouse is properly configured:

1. Go to **Inventory → Configuration → Warehouses**
2. Open your warehouse
3. Verify you have:
   - **Receipts** operation type (incoming)
   - **Delivery Orders** operation type (outgoing)
4. Check that default locations are set

#### Step 3: Test the Setup

Create a test credit note to verify everything works:

1. Create a customer credit note
2. Add a storable product
3. Post the credit note
4. Check that a delivery order was created

## Basic Operations

### Processing Customer Returns

When a customer returns products:

#### 1. Create Credit Note

1. Go to **Accounting → Customers → Credit Notes**
2. Click **Create**
3. Select the customer
4. Set the date
5. Add invoice lines with:
   - Product (must be storable type)
   - Quantity
   - Unit price

#### 2. Post the Credit Note

1. Review all information
2. Click **Confirm**
3. The system automatically creates a delivery order

#### 3. View Created Delivery Order

**Option A - Smart Button:**
- Click the **Stock Pickings** smart button at the top of the credit note

**Option B - Tab:**
- Go to the **Auto Stock Pickings** tab
- See all related pickings

#### 4. Process the Delivery

1. Open the delivery order
2. Click **Check Availability** (if using real-time inventory)
3. Set done quantities
4. Click **Validate**

### Processing Vendor Returns

When returning products to a supplier:

#### 1. Create Vendor Refund

1. Go to **Accounting → Vendors → Refunds**
2. Click **Create**
3. Select the vendor
4. Add bill lines with returned products

#### 2. Post the Refund

1. Review the refund
2. Click **Confirm**
3. A receipt is automatically created

#### 3. Process the Receipt

1. View the created receipt from the smart button
2. When products arrive back from vendor:
   - Open the receipt
   - Set received quantities
   - Validate the receipt

## Advanced Features

### Viewing All Auto-Generated Pickings

1. Go to **Inventory → Operations → Transfers**
2. Click **Filters**
3. Select **Auto-generated from Refunds**
4. View all automatically created stock movements

### Traceability

#### From Credit Note to Picking:
- Open credit note
- Click **Stock Pickings** smart button
- See all related deliveries/receipts

#### From Picking to Credit Note:
- Open stock picking
- See info banner showing source refund
- Click **View Source Refund** button

### Multi-Company Operations

If you use multiple companies:

1. Each company has its own automation setting
2. Configure per company in settings
3. Stock pickings are created in the same company as the credit note

### Product Types

The module automatically handles:

- **Storable Products**: Creates stock movements
- **Consumable Products**: Creates stock movements
- **Service Products**: Skipped (no stock movement needed)

## Best Practices

### 1. Warehouse Organization

- Maintain clear location structure
- Use dedicated return locations if needed
- Configure partner-specific locations for regular customers

### 2. Product Configuration

- Ensure products have correct type (storable/consumable)
- Set appropriate units of measure
- Use product variants when applicable

### 3. Credit Note Creation

- Always include accurate quantities
- Use correct unit of measure
- Add clear descriptions for traceability

### 4. Stock Validation

- Review auto-created pickings before validation
- Verify quantities match physical returns
- Check product conditions

### 5. Regular Monitoring

- Review auto-generated pickings daily
- Check for errors in server logs
- Validate that inventory matches accounting

## Workflow Examples

### Example 1: Simple Customer Return

**Scenario:** Customer returns 5 defective laptops

1. Create credit note:
   - Customer: ABC Company
   - Product: Laptop Model X
   - Quantity: 5
   - Price: $1,000 each

2. Post credit note
   - System creates delivery order automatically
   - Origin: Credit note reference
   - Product: 5 x Laptop Model X

3. Process return:
   - Customer ships products back
   - Receive products in warehouse
   - Validate delivery order
   - Products back in stock

### Example 2: Vendor Return

**Scenario:** Return 10 damaged monitors to supplier

1. Create vendor refund:
   - Vendor: Tech Supplies Inc.
   - Product: Monitor 24"
   - Quantity: 10
   - Price: $200 each

2. Post refund
   - System creates receipt automatically
   - Ready to process return

3. Ship to vendor:
   - Pack monitors
   - Validate receipt (removes from stock)
   - Track shipment to vendor

### Example 3: Partial Return

**Scenario:** Customer returns only some items from an invoice

1. Create credit note for returned items only
2. System creates delivery for those specific items
3. Original invoice remains for non-returned items

## FAQs

### Q: Can I disable automation for specific credit notes?

**A:** Currently, automation applies to all credit notes. To skip, you can:
- Temporarily disable the setting
- Delete the auto-created picking if not needed

### Q: What happens if the warehouse isn't configured?

**A:** The system will show an error message. Configure your warehouse with incoming/outgoing operation types first.

### Q: Can I modify the auto-created picking?

**A:** Yes! The picking is created in draft/confirmed state. You can:
- Change quantities
- Add or remove products
- Change locations
- Cancel if not needed

### Q: Does it work with product variants?

**A:** Yes, product variants are fully supported. Each variant is treated as a separate product.

### Q: What about serial numbers or lots?

**A:** The stock moves are created without lot/serial numbers. You assign them during validation of the picking.

### Q: Can I automatically validate pickings?

**A:** Currently, pickings are created but require manual validation. Auto-validation is planned for a future release.

### Q: Does it work with different units of measure?

**A:** Yes, the UOM from the credit note line is used in the stock move.

### Q: What if I have multiple warehouses?

**A:** The system uses the default warehouse for the company. For warehouse-specific routing, configure sales teams or operation types accordingly.

### Q: Can I see reports of auto-generated movements?

**A:** Use the filter in Inventory → Operations → Transfers and select "Auto-generated from Refunds" to see all automated movements.

### Q: What permissions are needed?

**A:** Users need:
- Accounting rights to post credit notes
- Inventory User rights to view/process pickings

## Getting Help

### Checking Logs

If something goes wrong:

1. Enable Developer Mode
2. Go to Settings → Technical → Logging
3. Search for "auto_stock_from_refunds"
4. Review error messages

### Common Issues

**No picking created:**
- Check automation is enabled
- Verify product is storable type
- Ensure quantities are positive
- Review server logs

**Wrong location:**
- Check partner location settings
- Verify warehouse configuration
- Review operation type settings

**Permission errors:**
- Ensure user has Inventory User rights
- Check company access rights

## Tips and Tricks

1. **Use Clear References:** Add clear descriptions to credit notes for better traceability

2. **Batch Processing:** Process multiple returns together, each creates its own picking

3. **Quality Control:** Use the auto-created picking as a quality checkpoint before accepting returns

4. **Custom Locations:** Set partner-specific return locations for frequent customers

5. **Reporting:** Export the filtered list of auto-generated pickings for analysis

6. **Integration:** Combine with quality control module for comprehensive return management
