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
from odoo.exceptions import ValidationError, UserError
from datetime import timedelta

class FleetVehicleInsurance(models.Model):
    _name = 'fleet.vehicle.insurance'
    _description = 'Vehicle Insurance'
    _rec_name = 'insurance_name'

    vehicle_id = fields.Many2one('fleet.vehicle', string="Vehicle")
    insurance_name = fields.Char(string="Insurance Name")
    insurance_company = fields.Char(string="Insurance Company")
    start_date = fields.Date(string="Start Date")
    end_date = fields.Date(string="End Date")
    policy_number = fields.Char(string="Policy Number")
    insurance_status = fields.Selection([
        ('active', 'Active'),
        ('about_to_expire', 'About to Expire'),
        ('expired', 'Expired'),
    ], string="Insurance Status", compute='_compute_insurance_status', store=True)
    
    start_date_formatted = fields.Char(string="Start Date", compute='_compute_dates_formatted')
    end_date_formatted = fields.Char(string="End Date", compute='_compute_dates_formatted')

    @api.depends('start_date', 'end_date')
    def _compute_dates_formatted(self):
        for rec in self:
            rec.start_date_formatted = rec.start_date.strftime('%d/%m/%Y') if rec.start_date else ''
            rec.end_date_formatted = rec.end_date.strftime('%d/%m/%Y') if rec.end_date else ''

    @api.depends('end_date')
    def _compute_insurance_status(self):
        today = fields.Date.today()
        for record in self:
            if record.end_date:
                days_until_expiry = (record.end_date - today).days
                
                if record.end_date < today:
                    record.insurance_status = 'expired'
                elif days_until_expiry <= 7:
                    record.insurance_status = 'about_to_expire'
                else:
                    record.insurance_status = 'active'
            else:
                record.insurance_status = 'expired'
                

    @api.onchange('start_date', 'end_date')
    def _check_dates(self):
        for record in self:
            if record.start_date and record.end_date:
                if record.end_date < record.start_date:
                    raise UserError("End date cannot be before start date!")
                

    @api.constrains('vehicle_id', 'end_date')
    def _check_insurance_timing(self):
        for record in self:
            if record.vehicle_id:
                existing_insurances = self.search([
                    ('vehicle_id', '=', record.vehicle_id.id),
                    ('id', '!=', record.id)
                ], order='end_date desc')
                
                if existing_insurances:
                    latest_insurance = existing_insurances[0]
                    
                    if record._origin or len(existing_insurances) > 0:
                        if latest_insurance.insurance_status == 'active':
                            if record.end_date:
                                today = fields.Date.today()
                                if record.end_date >= today:
                                    raise UserError(
                                        f"Cannot add new insurance. The current insurance is still active and expires on "
                                        f"{latest_insurance.end_date.strftime('%d-%m-%Y')}. "
                                    )
                                
    def _cron_update_insurance_status(self):
        """Cron job to update insurance status daily"""
        all_insurances = self.search([])
        all_insurances._compute_insurance_status()