# -*- coding: utf-8 -*-

from vsg import parser


class private_keyword(parser.keyword):
    """
    unique_id = private_incomplete_type_definition : private_keyword
    """

    def __init__(self, sString):
        super().__init__(sString)
