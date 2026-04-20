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
{
    'name': 'JT Fleet Transportation',
    'summary': 'Fleet Transportation',
    'version': '19.0.1.0.0',
    'author': 'Jupical Technologies Pvt. Ltd.',
    'maintainer': 'Jupical Technologies Pvt. Ltd.',
    'website': 'https://www.jupical.io',
    'license': 'LGPL-3',
    'depends': ['base', 'contacts','product','sale','sale_management'],
    'data': [
        'security/ir.model.access.csv',
        
        'data/sequence.xml',
        'data/ir_cron.xml',
        'data/block_reason_data.xml',
        'data/mail_template_data.xml',
        

        'views/fleet_vehicle_view.xml',
        'views/res_partner_inh_view.xml',
        'views/fleet_lr_entry_view.xml',
        'views/vehicle_insurance_view.xml',
        'views/contacts_drivers_view.xml',
        'views/lr_block_reason_view.xml',
        'views/vehicle_puc_view.xml',
        'views/vehicle_permit_view.xml',
<<<<<<< HEAD
=======
        'views/sale_order_inh_view.xml',


>>>>>>> [ADD] All the modules related to this project
        'views/menu.xml',

        'reports/fleet_lr_report_views.xml',
        'reports/fleet_lr_report_template.xml',

        'wizards/lr_block_wizard_view.xml',
        'wizards/lr_transfer_wizard_view.xml'
    ],
    'application': True,
    'installable': True,
    'auto_install': False,
}
