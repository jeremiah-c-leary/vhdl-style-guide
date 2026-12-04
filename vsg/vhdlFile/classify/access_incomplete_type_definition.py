# -*- coding: utf-8 -*-

from vsg.token import access_incomplete_type_definition as token
from vsg.vhdlFile import utils
from vsg.vhdlFile.classify import incomplete_subtype_indication


def detect(iToken, lObjects):
    """
    access_incomplete_type_definition ::=
        access incomplete_subtype_indication
    """

    if utils.is_next_token("access", iToken, lObjects):
        return classify(iToken, lObjects)
    return iToken


def classify(iToken, lObjects):
    iCurrent = utils.assign_next_token_required("access", token.access_keyword, iToken, lObjects)
    return incomplete_subtype_indication.classify(iCurrent, lObjects)
