from odoo import models, fields, api
from markupsafe import Markup

class SaleOrderInherit(models.Model):
    _inherit = 'sale.order'

    lr_ids = fields.One2many(
        'fleet.lr.entry',
        'sale_order_id',
        string="LR Entries"
    )
    lr_count = fields.Integer(
        string="LR Count",
        compute='_compute_lr_count'
    )

    consignor_id = fields.Many2one(
        'res.partner',
        string="Consignor",
        domain="[('is_driver', '=', False), ('user_ids', '=', False)]"
    )
    consignee_id = fields.Many2one(
        'res.partner',
        string="Consignee",
        domain="[('is_driver', '=', False), ('user_ids', '=', False)]"
    )
    from_city = fields.Char(string="From", related='consignor_id.city', readonly=True)
    to_city = fields.Char(string="To", related='consignee_id.city', readonly=True)
    vehicle_number = fields.Many2one(
        'fleet.vehicle',
        string="Vehicle"
    )
    loading_weight = fields.Float(string="Loading Weight")
    driver_id = fields.Many2one(
        'res.partner',
        string="Driver",
        domain="[('is_driver', '=', True), ('user_ids', '=', False)]"
    )

    def _compute_lr_count(self):
        for rec in self:
            rec.lr_count = len(rec.lr_ids)

    def action_confirm(self):
        res = super().action_confirm()
        for order in self:
            order._create_lr_entry()
        return res

    def _create_lr_entry(self):
        self.ensure_one()

        billing_rate = 0.0
        billing_value = 0.0
        product_id = False

        for line in self.order_line:
            if line.product_id.type == 'service':
                billing_rate = line.price_unit
                billing_value = line.price_subtotal
                product_id = line.product_id.id
                break

        lr = self.env['fleet.lr.entry'].create({
            'sale_order_id': self.id,
            'state': 'draft',
            'consignor_id': self.consignor_id.id or False,
            'consignee_id': self.consignee_id.id or False,
            'vehicle_number': self.vehicle_number.id or False,
            'driver_id': self.driver_id.id or False,
            'loading_weight': self.loading_weight,
            'billing_party_id': self.partner_invoice_id.id,
            'billing_rate': billing_rate,
            'billing_value': billing_value,
            'product_id': product_id,
            'date': fields.Date.today(),
        })

        self.message_post(
            body=Markup(
                f"✅ LR Entry <b>{lr.name}</b> has been automatically created "
                f"on sale order confirmation."
            ),
            message_type='comment',
            subtype_xmlid='mail.mt_note',
        )

    def action_view_lr_entries(self):
        self.ensure_one()
        return {
            'name': 'LR Entries',
            'type': 'ir.actions.act_window',
            'res_model': 'fleet.lr.entry',
            'view_mode': 'list,form',
            'domain': [('sale_order_id', '=', self.id)],
            'context': {'default_sale_order_id': self.id},
        }