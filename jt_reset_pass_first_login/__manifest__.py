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
    'name': 'JT Reset Password on First Login',
    'version': '19.0.1.0.0',
    'summary': 'Redirects users to the reset screen upon first login attempt.',
    'author': 'Jupical Technologies Pvt. Ltd.',
    'maintainer': 'Jupical Technologies Pvt. Ltd.',
    'category': 'Administration',
    'website': 'https://www.jupical.io',
    'depends': ['base', 'auth_signup', 'web'],
    'data': [
        'views/res_users_views.xml',
        'views/res_config_settings_views.xml',
        'views/reset_password_template.xml'
    ],
    'images': ['static/description/poster_image.gif'],
    'license': 'LGPL-3',
    'installable': True,
    'application': False,
    'post_init_hook': 'post_init_set_password_flag',
}