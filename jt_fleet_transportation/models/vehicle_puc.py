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

class FleetVehiclePUC(models.Model):
    _name = 'fleet.vehicle.puc'
    _description = 'Vehicle PUC'
    _rec_name = 'puc_number'
    _order = 'end_date desc'

    vehicle_id = fields.Many2one('fleet.vehicle',string="Vehicle")
    puc_number = fields.Char(string="PUC Certificate No")
    issuing_center = fields.Char(string="Issuing Center")
    start_date = fields.Date(string="Issue Date")
    end_date = fields.Date(string="Expiry Date")

    puc_status = fields.Selection([
        ('active', 'Active'),
        ('about_to_expire', 'About to Expire'),
        ('expired', 'Expired'),
    ], compute='_compute_puc_status', string="PUC Status", store=True)

    @api.depends('end_date')
    def _compute_puc_status(self):
        today = fields.Date.today()
        for record in self:
            if record.end_date:
                days_until_expiry = (record.end_date - today).days
                
                if record.end_date < today:
                    record.puc_status = 'expired'
                elif days_until_expiry <= 7:
                    record.puc_status = 'about_to_expire'
                else:
                    record.puc_status = 'active'
            else:
                record.puc_status = 'expired'


    @api.onchange('start_date', 'end_date')
    def _check_dates(self):
        for record in self:
            if record.start_date and record.end_date:
                if record.end_date < record.start_date:
                    raise UserError("End date cannot be before start date!")

    @api.constrains('vehicle_id', 'end_date')
    def _check_puc_timing(self):
        for record in self:
            if record.vehicle_id:
                existing_pucs = self.search([
                    ('vehicle_id', '=', record.vehicle_id.id),
                    ('id', '!=', record.id)
                ], order='end_date desc')
                
                if existing_pucs:
                    latest_puc = existing_pucs[0]
                    
                    if record._origin or len(existing_pucs) > 0:
                        if latest_puc.puc_status == 'active':
                            if record.end_date:
                                today = fields.Date.today()
                                if record.end_date >= today:
                                    raise UserError(
                                        f"Cannot add new PUC. The current PUC is still active and expires on "
                                        f"{latest_puc.end_date.strftime('%d-%m-%Y')}. "
                                    )

    
