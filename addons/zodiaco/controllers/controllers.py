# -*- coding: utf-8 -*-
# from odoo import http


# class Zodiaco(http.Controller):
#     @http.route('/zodiaco/zodiaco', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/zodiaco/zodiaco/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('zodiaco.listing', {
#             'root': '/zodiaco/zodiaco',
#             'objects': http.request.env['zodiaco.zodiaco'].search([]),
#         })

#     @http.route('/zodiaco/zodiaco/objects/<model("zodiaco.zodiaco"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('zodiaco.object', {
#             'object': obj
#         })

