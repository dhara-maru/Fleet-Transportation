# -*- coding: utf-8 -*-
##############################################################################
#
#    Jupical Technologies Pvt. Ltd.
#    Copyright (C) 2018-TODAY Jupical Technologies(<http://www.jupical.com>).
#    Author: Jupical Technologies Pvt. Ltd.(<http://www.jupical.com>)
#    you can modify it under the terms of the GNU LESSER
#    GENERAL PUBLIC LICENSE (LGPL v3), Version 3.
#
#    It is forbidden to publish, distribute, sublicense, or sell copies
#    of the Software or modified copies of the Software.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU LESSER GENERAL PUBLIC LICENSE (LGPL v3) for more details.
#
#    You should have received a copy of the GNU LESSER GENERAL PUBLIC LICENSE
#    GENERAL PUBLIC LICENSE (LGPL v3) along with this program.
#    If not, see <http://www.gnu.org/licenses/>.
#
##############################################################################

from odoo import models, fields, api


class FleetLrEntry(models.Model):
    _name = 'fleet.lr.entry'
    _description = "LR Entries"
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'name'

    name = fields.Char(string="Lr. No",  copy=False, default='New')
    state = fields.Selection([('draft', 'New'),
                              ('on_the_way', 'On The Way'),
                              ('blocked', 'Blocked'),
                              ('transferred', 'Transferred'),
                              ('delivered', 'Delivered'),],
                            string="State", default='draft', tracking=True)
    fleet_id = fields.Many2one('fleet.vehicle', string="ID")
    partner_id = fields.Many2one('res.partner', string="Partner")
    block_reason_id = fields.Many2one('lr.block.reason', string='Block Reason')
    block_note = fields.Text(string='Block Note')


    # ================= GENERAL DETAILS =================

    consignor_id = fields.Many2one('res.partner', string="Consignor",domain="[('is_driver', '=', False), ('user_ids', '=', False)]")
    consignee_id = fields.Many2one('res.partner', string="Consignee",domain="[('is_driver', '=', False), ('user_ids', '=', False)]")
    vehicle_number = fields.Many2one('fleet.vehicle',string="Vehicle Number")
    date = fields.Date(string="Date")
    date_formatted = fields.Char(string='Date', compute='_compute_date_formatted', store=False)

    
    bilty = fields.Selection([
        ('bilty_own', 'Own'),
        ('bilty_group', 'Group')], string="Bilty")
    bilty_owner_id = fields.Many2one('res.partner', string="Bilty Owner", domain="[('user_ids', '=', False)]")
    bill_type = fields.Selection([
        ('billed_to', 'Billed To'),
        ('billed_from', 'Billed From')], string="Bill Type")
    ch_no = fields.Integer(string="Ch.No")
    from_city_id = fields.Char(string="From",related='consignor_id.city')
    to_city_id = fields.Char(string="To", related='consignee_id.city')
    product_id = fields.Many2one('product.product', string="Loading Item")
    loading_weight = fields.Float(string="Loading Weight")
    changed_weight = fields.Float(string="Changed Weight")
    unloading_weight = fields.Float(string="Unloading Weight")
    wt_type = fields.Selection([
        ('mt', 'MT'),
        ('wt', 'WT')], string="Wt Type")
    packages = fields.Char(string="Pkgs")
    driver_id = fields.Many2one('res.partner',string="Driver",domain="[('is_driver', '=', True), ('user_ids', '=', False)]")
    gst_by = fields.Selection([
        ('consignor', 'Consignor'),
        ('consignee', 'Consignee'),
        ('transporter', 'Transporter'),
        ('exampted', 'Exampted'),
        ('deliver_to', 'Deliver To')
    ], string="GST By")

    # ================= VEHICLE DETAILS =================

    vehicle_owner_id = fields.Many2one('res.partner', string="Vehicle Owner", domain="[('user_ids', '=', False)]")
    ownership = fields.Selection(
    related="vehicle_number.ownership",
    string="Ownership",
    store=True)
    vehicle_rate = fields.Float(string="Rate")
    vehicle_cons = fields.Selection([
        ('paid', 'Paid'),
        ('to_pay', 'To Pay'),
        ('tbb', 'To Be Billed')
    ], string="Vehicle Cons.")

    # =================  BILLING DETAILS =================

    billing_party_id = fields.Many2one('res.partner', string="Party", domain="[('user_ids', '=', False)]")
    billing_rate = fields.Float(string="Billing Rate")
    tp_no = fields.Char(string="TP No.")
    boe_no = fields.Char(string="BOE No.")
    ewyb_no = fields.Char(string="EWY Bill No.")
    inv_no = fields.Char(string="Inv No.")
    billing_cons = fields.Selection([
        ('paid', 'Paid'),
        ('to_pay', 'To Pay'),
        ('tbb', 'To Be Billed')
    ], string="Billing Cons.")
    billing_value = fields.Float(string="Value")

    pump_line_ids = fields.One2many('fleet.lr.pump.line', 'lr_id', string="Pump Details")
    bank_adv_line_ids = fields.One2many('fleet.lr.bank.adv.line', 'lr_id', string="Bank Advance")
    trans_ded_line_ids = fields.One2many('fleet.lr.trans.ded.line', 'lr_id', string="Transporter Deduction")
    trans_other_line_ids = fields.One2many('fleet.lr.trans.other.line', 'lr_id', string="Transporter Other")
    party_adv_line_ids = fields.One2many('fleet.lr.party.adv.line', 'lr_id', string="Party Advance")
    party_ded_line_ids = fields.One2many('fleet.lr.party.ded.line', 'lr_id', string="Party Deduction")
    party_other_line_ids = fields.One2many('fleet.lr.party.other.line', 'lr_id', string="Party Other")
    trip_exp_line_ids = fields.One2many('fleet.lr.trip.exp.line', 'lr_id', string="Trip Expense")
    

    total_revenue = fields.Float(compute='_compute_lr_financials', string="Total Revenue", store=True)
    total_cost = fields.Float(compute='_compute_lr_financials', string="Total Cost", store=True)
    total_profit = fields.Float(compute='_compute_lr_financials', string="Total Profit", store=True)


    sale_order_id = fields.Many2one(
    'sale.order', 
    string="Sale Order", 
    readonly=True,
    ondelete='set null'
    )

    @api.depends('billing_rate', 'loading_weight', 'billing_value', 
                 'pump_line_ids.pump_total', 'trip_exp_line_ids.trip_exp_amount', 'vehicle_rate')
    def _compute_lr_financials(self):
        for rec in self:
            # revenue
            revenue = rec.billing_value or (rec.billing_rate * rec.loading_weight)
            
            # costs
            pump_costs = sum(rec.pump_line_ids.mapped('pump_total'))
            trip_costs = sum(rec.trip_exp_line_ids.mapped('trip_exp_amount'))
            vehicle_hire_cost = rec.vehicle_rate
            
            total_cost = pump_costs + trip_costs + vehicle_hire_cost
            
            rec.total_revenue = revenue
            rec.total_cost = total_cost

            # profit
            rec.total_profit = revenue - total_cost


    @api.depends('date')
    def _compute_date_formatted(self):
        for record in self:
            if record.date:
                record.date_formatted = record.date.strftime('%d/%m/%Y')
            else:
                record.date_formatted = ''


    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                current_year = fields.Date.today().year
                seq = self.env['ir.sequence'].next_by_code('fleet.lr.entry.seq') or '0001'
                vals['name'] = f'LR/{current_year}/{seq}'
        return super().create(vals_list)
    
   

    def action_load(self):
        for rec in self:
            rec.state = 'on_the_way'

    def action_block(self):
        self.ensure_one()
        return {
            'name': 'Block LR Entry',
            'type': 'ir.actions.act_window',
            'res_model': 'fleet.lr.block.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'active_id': self.id},
        }

    def action_deliver(self):
        template_id = self.env.ref('jt_fleet_transportation.email_template_lr_delivery', raise_if_not_found=False)
        
        for rec in self:
            rec.state = 'delivered'
            
            if rec.vehicle_number:
                rec.vehicle_number._compute_vehicle_status()
<<<<<<< HEAD
=======
            
            if template_id and rec.consignee_id and rec.consignee_id.email:
                template_id.send_mail(rec.id, force_send=True)
                rec.message_post(body="Delivery confirmation email sent to Consignee: %s" % rec.consignee_id.name)
            elif not rec.consignee_id.email:
                rec.message_post(body="Could not send delivery email: Consignee does not have an email address.")

>>>>>>> [ADD] All the modules related to this project
        return {
            'effect': {
                'fadeout': 'slow',
                'message': 'Vehicle successfully Delivered! 🚚',
                'type': 'rainbow_man',
            }
        }

    def action_send_again(self):
        for rec in self:
            rec.state = 'on_the_way'


    def action_open_transfer_wizard(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Transfer LR',
            'res_model': 'fleet.lr.transfer.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_lr_id': self.id,
                'current_vehicle_id': self.vehicle_number.id,
            }
        }
