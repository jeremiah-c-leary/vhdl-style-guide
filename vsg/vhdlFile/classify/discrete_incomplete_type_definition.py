# -*- coding: utf-8 -*-

from vsg.token import discrete_incomplete_type_definition as token
from vsg.vhdlFile import utils


def detect(iToken, lObjects):
    """
    discrete_incomplete_type_definition ::=
        ( <> )
    """

    if utils.is_next_token("(", iToken, lObjects):
        return classify(iToken, lObjects)
    return iToken


def classify(iToken, lObjects):
    iCurrent = utils.assign_next_token_required("(", token.open_parenthesis, iToken, lObjects)
    iCurrent = utils.assign_next_token_required("<>", token.undefined_range, iCurrent, lObjects)
    iCurrent = utils.assign_next_token_required(")", token.close_parenthesis, iCurrent, lObjects)
    return iCurrent
