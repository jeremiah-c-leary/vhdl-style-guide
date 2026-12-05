# -*- coding: utf-8 -*-

from vsg.token import integer_incomplete_type_definition as token
from vsg.vhdlFile import utils


def detect(iToken, lObjects):
    """
    integer_incomplete_type_definition ::=
        range <>
    """

    if utils.is_next_token("range", iToken, lObjects):
        return classify(iToken, lObjects)
    return iToken


def classify(iToken, lObjects):
    iCurrent = utils.assign_next_token_required("range", token.range_keyword, iToken, lObjects)
    iCurrent = utils.assign_next_token_required("<>", token.undefined_range, iCurrent, lObjects)
    return iCurrent
