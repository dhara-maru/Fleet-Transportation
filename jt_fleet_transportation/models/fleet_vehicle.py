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
    puc_number = fields.Char(string="PUC Number")
    ownership = fields.Selection([
        ('own', 'Own'),
        ('group', 'Group'),
    ], string="Ownership")


    insurance_ids = fields.One2many('fleet.vehicle.insurance', 'vehicle_id', string="Insurances")
    insurance_count = fields.Integer(string="Insurance Count", compute='_compute_insurance_count')
    
  
    @api.depends('insurance_ids', 'insurance_ids.insurance_status', 'insurance_ids.end_date')
    def _compute_vehicle_insurance_status(self):
        for record in self:
            active_insurance = record.insurance_ids.filtered(lambda x: x.insurance_status == 'active')
            about_to_expire = record.insurance_ids.filtered(lambda x: x.insurance_status == 'about_to_expire')
            
            if active_insurance:
                record.insurance_status = 'active'
            elif about_to_expire:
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
    
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('fleet_sequence', 'New') == 'New':
                current_year = fields.Date.today().year
                seq = self.env['ir.sequence'].next_by_code('fleet.vehicle.seq') or '0001'
                vals['fleet_sequence'] = f'FV/{current_year}/{seq}'
        return super().create(vals_list)
    
