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

class FleetVehiclePermit(models.Model):
    _name = 'fleet.vehicle.permit'
    _description = 'Vehicle Permit'
    _rec_name = 'permit_number'
    _order = 'end_date desc'

    vehicle_id = fields.Many2one('fleet.vehicle',string="Vehicle")
    permit_type = fields.Selection([
        ('national', 'National'),
        ('state', 'State'),
        ('local', 'Local'),
    ], string="Permit Type")
    permit_number = fields.Char(string="Permit Number")
    issuing_authority = fields.Char(string="Issuing Authority")
    start_date = fields.Date(string="Start Date")
    end_date = fields.Date(string="End Date")

    permit_status = fields.Selection([
        ('active', 'Active'),
        ('about_to_expire', 'About to Expire'),
        ('expired', 'Expired'),
    ], string="Permit Status", compute='_compute_permit_status', store=True)

    @api.depends('end_date')
    def _compute_permit_status(self):
        today = fields.Date.today()
        for rec in self:
            if not rec.end_date:
                rec.permit_status = 'expired'
            elif rec.end_date < today:
                rec.permit_status = 'expired'
            elif (rec.end_date - today).days <= 7:
                rec.permit_status = 'about_to_expire'
            else:
                rec.permit_status = 'active'

    @api.onchange('start_date', 'end_date')
    def _check_dates(self):
        for rec in self:
            if rec.start_date and rec.end_date and rec.end_date < rec.start_date:
                raise UserError("End date cannot be before start date.")
            

