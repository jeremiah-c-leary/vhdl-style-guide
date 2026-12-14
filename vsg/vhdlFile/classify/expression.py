# -*- coding: utf-8 -*-

from vsg import parser
from vsg.vhdlFile import utils
from vsg.vhdlFile.classify import bit_string_literal, external_name


def classify(iToken, lObjects):
    """
    expression ::=
        condition_operator primary
      | logical_expression
    """
    return utils.assign_token(lObjects, iToken, parser.todo)


def classify_until(lUntils, iToken, lObjects, oType=parser.todo):
    """
    expression ::=
        condition_operator primary
      | logical_expression
    """
    iCurrent = iToken
    iStop = len(lObjects) - 1
    iOpenParenthesis = 0
    iCloseParenthesis = 0
    iPrevious = 0
    while iCurrent < iStop:
        if iCurrent == iPrevious:
            break
        iPrevious = iCurrent
        iCurrent = utils.find_next_token(iCurrent, lObjects)
        if utils.token_is_open_parenthesis(iCurrent, lObjects):
            iOpenParenthesis += 1
        if utils.token_is_close_parenthesis(iCurrent, lObjects):
            iCloseParenthesis += 1

        if iOpenParenthesis < iCloseParenthesis:
            break

        sValue = lObjects[iCurrent].get_lower_value()
        if sValue in lUntils and sValue != ")":
            # These can also appear inside parenthesis, where they do not end the expression
            if iOpenParenthesis == iCloseParenthesis or sValue not in [",", "=>", "|"]:
                break

        iPrevious = iCurrent
        for oToken in [external_name, bit_string_literal]:
            if iPrevious == iCurrent:
                iCurrent = oToken.detect(iCurrent, lObjects)

        if iPrevious == iCurrent:
            utils.assign_special_tokens(lObjects, iCurrent, oType)
            iCurrent += 1
    return iCurrent
