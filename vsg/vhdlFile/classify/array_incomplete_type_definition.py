# -*- coding: utf-8 -*-

from vsg.token import array_incomplete_type_definition as token
from vsg.vhdlFile import utils
from vsg.vhdlFile.classify import (
    array_index_incomplete_type_list,
    incomplete_subtype_indication,
)


def detect(iToken, lObjects):
    """
    array_incomplete_type_definition ::=
        array ( array_index_incomplete_type_list ) of *element*_incomplete_subtype_indication
    """

    if utils.is_next_token("array", iToken, lObjects):
        return classify(iToken, lObjects)
    return iToken


def classify(iToken, lObjects):
    iCurrent = utils.assign_next_token_required("array", token.array_keyword, iToken, lObjects)
    iCurrent = utils.assign_next_token_required("(", token.open_parenthesis, iCurrent, lObjects)
    iCurrent = array_index_incomplete_type_list.classify(iCurrent, lObjects)
    iCurrent = utils.assign_next_token_required(")", token.close_parenthesis, iCurrent, lObjects)
    iCurrent = utils.assign_next_token_required("of", token.of_keyword, iCurrent, lObjects)
    return incomplete_subtype_indication.classify(iCurrent, lObjects)
