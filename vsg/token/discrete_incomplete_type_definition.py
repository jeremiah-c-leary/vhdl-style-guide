# -*- coding: utf-8 -*-

from vsg import parser


class open_parenthesis(parser.open_parenthesis):
    """
    unique_id = discrete_incomplete_type_definition : open_parenthesis
    """

    def __init__(self, sString="("):
        super().__init__()


class undefined_range(parser.undefined_range):
    """
    unique_id = discrete_incomplete_type_definition : undefined_range
    """

    def __init__(self, sString="<>"):
        super().__init__()


class close_parenthesis(parser.close_parenthesis):
    """
    unique_id = discrete_incomplete_type_definition : close_parenthesis
    """

    def __init__(self, sString=")"):
        super().__init__()
