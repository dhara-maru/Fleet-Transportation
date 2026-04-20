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
from odoo.exceptions import UserError
from datetime import date

class FleetVehicle(models.Model):
    _name = 'fleet.vehicle'
    _description = "Vehicles"
    _rec_name = 'vehicle_number'

    fleet_sequence = fields.Char(string="Sr. No", copy=False, default='New')
    vehicle_number = fields.Char(string="Vehicle Number")
    make = fields.Char(string="Make")
    model = fields.Char(string="Model")
    make_year = fields.Char(string="Make Year")

    insurance_status = fields.Selection([
        ('active', 'Active'),
        ('about_to_expire', 'About to Expire'),
        ('expired', 'Expired'),
        ('none', 'No Insurance'),
    ], string="Insurance Status", compute='_compute_vehicle_insurance_status', store=True)

    ownership = fields.Selection([
        ('own', 'Own'),
        ('group', 'Group'),
    ], string="Ownership")

    puc_status = fields.Selection([
        ('active', 'Active'),
        ('about_to_expire', 'About to Expire'),
        ('expired', 'Expired'),
        ('none', 'No PUC'),
    ], string="PUC Status", compute='_compute_vehicle_puc_status', store=True)

    permit_status = fields.Selection([
        ('active', 'Active'),
        ('about_to_expire', 'About to Expire'),
        ('expired', 'Expired'),
        ('none', 'No Permit'),
    ], compute='_compute_vehicle_permit_status', store=True)

    insurance_ids = fields.One2many('fleet.vehicle.insurance', 'vehicle_id', string="Insurances")
    insurance_count = fields.Integer(string="Insurance Count", compute='_compute_insurance_count')
        
    puc_ids = fields.One2many('fleet.vehicle.puc','vehicle_id',string="PUC History")
    puc_count = fields.Integer(string="PUC Count",compute="_compute_puc_count")

    permit_ids = fields.One2many('fleet.vehicle.permit','vehicle_id',string="Permits")
    permit_count = fields.Integer(string="Permit Count",compute="_compute_permit_count")

    is_idle = fields.Boolean(string="Is Idle", compute="_compute_vehicle_status", store=True)
    idle_days = fields.Integer(string="Days Idle", compute="_compute_vehicle_status")
    last_trip_date = fields.Date(string="Last Trip Date", compute="_compute_vehicle_status", store=True)

<<<<<<< HEAD
=======

>>>>>>> [ADD] All the modules related to this project
    @api.depends('vehicle_number')
    def _compute_vehicle_status(self):
        for record in self:
            last_lr = self.env['fleet.lr.entry'].search([
                ('vehicle_number', '=', record.id)
            ], order='date desc', limit=1)

            active_states = ['draft', 'on_the_way', 'blocked', 'transferred']
            
            if last_lr:
                record.last_trip_date = last_lr.date
                if last_lr.state in active_states:
                    record.is_idle = False
                    record.idle_days = 0
                else:
                    record.is_idle = True
                    if last_lr.date:
                        delta = date.today() - last_lr.date
                        record.idle_days = max(0, delta.days)
                    else:
                        record.idle_days = 0
            else:
                record.is_idle = True
                record.last_trip_date = False
                record.idle_days = 0
  
  
    @api.depends('insurance_ids', 'insurance_ids.insurance_status', 'insurance_ids.end_date')
    def _compute_vehicle_insurance_status(self):
        for record in self:
            active_insurance = record.insurance_ids.filtered(lambda x: x.insurance_status == 'active')
            about_to_expire_insurance = record.insurance_ids.filtered(lambda x: x.insurance_status == 'about_to_expire')
            
            if active_insurance:
                record.insurance_status = 'active'
            elif about_to_expire_insurance:
                record.insurance_status = 'about_to_expire'
            elif record.insurance_ids:
                record.insurance_status = 'expired'
            else:
                record.insurance_status = 'none'

    def _compute_insurance_count(self):
        for record in self:
            record.insurance_count = len(record.insurance_ids)

    def action_view_insurances(self):
        return {
            'name': 'Insurances',
            'type': 'ir.actions.act_window',
            'res_model': 'fleet.vehicle.insurance',
            'view_mode': 'list,form',
            'domain': [('vehicle_id', '=', self.id)],
            'context': {'default_vehicle_id': self.id},
        }
    

    @api.depends('puc_ids', 'puc_ids.puc_status', 'puc_ids.end_date')
    def _compute_vehicle_puc_status(self):
        for record in self:
            active_puc = record.puc_ids.filtered(lambda x: x.puc_status == 'active')
            about_to_expire_puc = record.puc_ids.filtered(lambda x: x.puc_status == 'about_to_expire')
            
            if active_puc:
                record.puc_status = 'active'
            elif about_to_expire_puc:
                record.puc_status = 'about_to_expire'
            elif record.puc_ids:
                record.puc_status = 'expired'
            else:
                record.puc_status = 'none'

    def _compute_puc_count(self):
        for rec in self:
            rec.puc_count = len(rec.puc_ids)

    def action_view_puc(self):
        return {
            'name': 'PUC',
            'type': 'ir.actions.act_window',
            'res_model': 'fleet.vehicle.puc',
            'view_mode': 'list,form',
            'domain': [('vehicle_id', '=', self.id)],
            'context': {
                'default_vehicle_id': self.id
            }
        }

    def _compute_permit_count(self):
        for rec in self:
            rec.permit_count = len(rec.permit_ids)

    @api.depends('permit_ids', 'permit_ids.permit_status', 'permit_ids.end_date')
    def _compute_vehicle_permit_status(self):
        for rec in self:
            active = rec.permit_ids.filtered(lambda x: x.permit_status == 'active')
            about = rec.permit_ids.filtered(lambda x: x.permit_status == 'about_to_expire')

            if active:
                rec.permit_status = 'active'
            elif about:
                rec.permit_status = 'about_to_expire'
            elif rec.permit_ids:
                rec.permit_status = 'expired'
            else:
                rec.permit_status = 'none'

    def action_view_permit(self):
        return {
            'name': 'Permits',
            'type': 'ir.actions.act_window',
            'res_model': 'fleet.vehicle.permit',
            'view_mode': 'list,form',
            'domain': [('vehicle_id', '=', self.id)],
            'context': {'default_vehicle_id': self.id},
        }
        
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            vehicle_no = vals.get('vehicle_number')
            if vehicle_no:
                existing = self.search([
                    ('vehicle_number', '=', vehicle_no)
                ], limit=1)
                if existing:
                    raise UserError(
                        f"Vehicle with number '{vehicle_no}' already exists!"
                    )
            if vals.get('fleet_sequence', 'New') == 'New':
                current_year = fields.Date.today().year
                seq = self.env['ir.sequence'].next_by_code('fleet.vehicle.seq') or '0001'
                vals['fleet_sequence'] = f'FV/{current_year}/{seq}'
        return super().create(vals_list)
    
    def write(self, vals):
        for record in self:
            vehicle_no = vals.get('vehicle_number')
            if vehicle_no:
                existing = self.search([
                    ('vehicle_number', '=', vehicle_no),
                    ('id', '!=', record.id)
                ], limit=1)
                if existing:
                    raise UserError(
                        f"Vehicle with number '{vehicle_no}' already exists!"
                    )

        return super().write(vals)

    
