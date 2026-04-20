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
from urllib.parse import urlencode
from odoo import http, fields
from odoo.http import request
from odoo.addons.web.controllers.home import Home


class ForcePasswordReset(Home):

    @http.route('/web/login', type='http', auth='public', website=True)
    def web_login(self, redirect=None, **kw):
        response = super().web_login(redirect=redirect, **kw)

        if request.params.get('login_success') and request.session.uid:
            user = request.env['res.users'].sudo().browse(request.session.uid)

            periodic_reset = False
            if user.company_id.password_expiry_days > 0 and user.last_password_reset:
                delta = fields.Datetime.now() - user.last_password_reset
                if delta.days >= user.company_id.password_expiry_days:
                    periodic_reset = True

            if (
                user.company_id.enable_force_password_reset
                and user.active
                and (user.needs_password_reset or periodic_reset)
            ):
                token = user.generate_force_reset_token()

                request.env.cr.commit()
                request.session.logout(keep_db=True)

                query = urlencode({'token': token})
                return request.redirect(f'/web/force_reset?{query}')

        return response

    @http.route('/web/force_reset', type='http', auth='public', website=True)
    def force_reset(self, **kw):
        token = kw.get('token')

        if not token:
            return request.redirect('/web/login')

        user = request.env['res.users'].sudo().get_user_from_reset_token(token)
        if not user:
            return request.redirect('/web/login?error=expired')

        error = None

        if request.httprequest.method == 'POST':
            password = kw.get('password')
            confirm_password = kw.get('confirm_password')

            if not password:
                error = "Please enter a password."
            elif password != confirm_password:
                error = "Passwords do not match. Please try again."
            else:
                user.sudo().write({
                    'password': password,
                    'needs_password_reset': False,
                    'last_password_reset': fields.Datetime.now(),
                })
                user.clear_force_reset_token()

                request.env.cr.commit()

                credential = {
                    'login': user.login,
                    'password': password,
                    'type': 'password',
                }
                request.session.authenticate(request.env, credential)
                return request.redirect('/web')

        return request.render('auth_signup.reset_password', {
            'token': token,
            'login': user.login,
            'name': user.name,
            'error': error,
        })