# -*- coding: utf-8 -*-

from vsg.token import physical_incomplete_type_definition as token
from vsg.vhdlFile import utils


def detect(iToken, lObjects):
    """
    physical_incomplete_type_definition ::=
        units <>
    """

    if utils.is_next_token("units", iToken, lObjects):
        return classify(iToken, lObjects)
    return iToken


def classify(iToken, lObjects):
    iCurrent = utils.assign_next_token_required("units", token.units_keyword, iToken, lObjects)
    iCurrent = utils.assign_next_token_required("<>", token.undefined_range, iCurrent, lObjects)
    return iCurrent
