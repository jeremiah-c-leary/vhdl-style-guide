# -*- coding: utf-8 -*-

from vsg.token import anonymous_type_indication as token
from vsg.vhdlFile import utils
from vsg.vhdlFile.classify import incomplete_type_definition


def classify(iToken, lObjects):
    """
    anonymous_type_indication ::=
        type is incomplete_type_definition
    """

    iCurrent = utils.assign_next_token_required("type", token.type_keyword, iToken, lObjects)
    iCurrent = utils.assign_next_token_required("is", token.is_keyword, iCurrent, lObjects)
    return incomplete_type_definition.detect(iCurrent, lObjects)
