# -*- coding: utf-8 -*-

from vsg.token import array_index_incomplete_type_list as token
from vsg.vhdlFile import utils
from vsg.vhdlFile.classify import array_index_incomplete_type


def classify(iToken, lObjects):
    """
    array_index_incomplete_type_list ::=
        array_index_incomplete_type { , array_index_incomplete_type }
    """

    iCurrent = array_index_incomplete_type.classify(iToken, lObjects)

    while utils.is_next_token(",", iCurrent, lObjects):
        iCurrent = utils.assign_next_token_required(",", token.comma, iCurrent, lObjects)
        iCurrent = array_index_incomplete_type.classify(iCurrent, lObjects)

    return iCurrent
