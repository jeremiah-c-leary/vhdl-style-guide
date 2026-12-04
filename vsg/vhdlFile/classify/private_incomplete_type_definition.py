# -*- coding: utf-8 -*-

from vsg.token import private_incomplete_type_definition as token
from vsg.vhdlFile import utils


def detect(iToken, lObjects):
    """
    private_incomplete_type_definition ::=
        private
    """

    if utils.is_next_token("private", iToken, lObjects):
        return classify(iToken, lObjects)
    return iToken


def classify(iToken, lObjects):
    iCurrent = utils.assign_next_token_required("private", token.private_keyword, iToken, lObjects)
    return iCurrent
