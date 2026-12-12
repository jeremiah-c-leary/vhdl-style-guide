# -*- coding: utf-8 -*-

from vsg import parser


class units_keyword(parser.keyword):
    """
    unique_id = physical_incomplete_type_definition : units_keyword
    """

    def __init__(self, sString):
        super().__init__(sString)


class undefined_range(parser.undefined_range):
    """
    unique_id = physical_incomplete_type_definition : undefined_range
    """

    def __init__(self, sString="<>"):
        super().__init__()
