# -*- coding: utf-8 -*-
from odoo import _, api, fields, models


class ProjectProject(models.Model):
    _inherit = 'project.project'

    lokasi_proyek = fields.Text('Lokasi Proyek')
    source_aplikasi_pendukung = fields.Char('Source Aplikasi Pendukung', help='Link URL aplikasi pendukung')
    daftar_pekerja_remote = fields.Json('Daftar Pekerja Remote')    
