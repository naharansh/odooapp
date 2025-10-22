# from odoo import http


# class Class(http.Controller):
#     @http.route('/class/class', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/class/class/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('class.listing', {
#             'root': '/class/class',
#             'objects': http.request.env['class.class'].search([]),
#         })

#     @http.route('/class/class/objects/<model("class.class"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('class.object', {
#             'object': obj
#         })

