# -*- coding: utf-8 -*-

from vsg.token import scalar_incomplete_type_definition as token
from vsg.vhdlFile import utils


def detect(iToken, lObjects):
    """
    scalar_incomplete_type_definition ::=
        <>
    """

    if utils.is_next_token("<>", iToken, lObjects):
        return classify(iToken, lObjects)
    return iToken


def classify(iToken, lObjects):
    iCurrent = utils.assign_next_token_required("<>", token.undefined_range, iToken, lObjects)
    return iCurrent
