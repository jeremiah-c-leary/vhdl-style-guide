# -*- coding: utf-8 -*-

from vsg.token import file_incomplete_type_definition as token
from vsg.vhdlFile import utils
from vsg.vhdlFile.classify import incomplete_type_mark


def detect(iToken, lObjects):
    """
    file_incomplete_type_definition ::=
        file of incomplete_type_mark
    """

    if utils.is_next_token("file", iToken, lObjects):
        return classify(iToken, lObjects)
    return iToken


def classify(iToken, lObjects):
    iCurrent = utils.assign_next_token_required("file", token.file_keyword, iToken, lObjects)
    iCurrent = utils.assign_next_token_required("of", token.of_keyword, iCurrent, lObjects)
    return incomplete_type_mark.classify(iCurrent, lObjects)
