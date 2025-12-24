# Changelog

All notable changes to the Auto Stock from Refunds module will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [18.0.1.0.0] - 2024-12-24

### Added
- Initial release for Odoo 18.0
- Automatic delivery order creation from customer credit notes (out_refund)
- Automatic receipt creation from vendor returns/refunds (in_refund)
- Configuration setting to enable/disable automation per company
- Smart button on credit notes to view auto-generated stock pickings
- Notebook tab on credit notes showing related stock pickings
- Information banner on stock pickings showing source refund
- Button on stock pickings to view source refund document
- Filter in stock picking list to show only auto-generated pickings
- Full traceability between accounting and inventory documents
- Comprehensive error handling and logging
- Support for multi-company operations
- Automatic confirmation of created stock pickings
- Only processes storable products (product and consumable types)
- Respects product UOM (Unit of Measure)
- Detailed README and documentation
- Installation guide
- HTML description for Odoo App Store

### Technical Details
- Extended `account.move` model with auto-picking logic
- Extended `stock.picking` model with refund relationship
- Extended `res.company` with automation configuration
- Extended `res.config.settings` with user interface
- Added views for account moves and stock pickings
- Implemented proper access rights and security rules

### Dependencies
- account
- stock
- sale_stock
- purchase_stock

## [Unreleased]

### Planned Features
- Option to auto-validate created pickings
- Configurable validation policies (immediate, scheduled, manual)
- Support for partial returns
- Email notifications when pickings are created
- Advanced filtering and reporting
- Integration with quality control module
- Support for serial/lot numbers from credit note
- Multi-location support per invoice line
- Custom picking type selection per partner
- Batch processing for multiple credit notes

### Known Issues
- None reported yet

## Version History

- **18.0.1.0.0** - Initial release (December 24, 2024)
